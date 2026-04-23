import re
import unicodedata
from pathlib import Path

import camelot
import pandas as pd
import pdfplumber
from docx import Document


def ensure_directories():
    base_dir = Path(__file__).resolve().parent
    (base_dir / "upload").mkdir(parents=True, exist_ok=True)
    (base_dir / "data").mkdir(parents=True, exist_ok=True)
    (base_dir / "image").mkdir(parents=True, exist_ok=True)


def sanitize_filename(text: str, fallback: str = "arquivo") -> str:
    """
    Sanitiza nome para uso seguro em nome de arquivo.
    """
    if not text:
        return fallback

    text = str(text).strip()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[-\s]+", "_", text).strip("_")

    return text[:120] if text else fallback


def normalize_cell(value):
    if value is None:
        return ""
    return str(value).strip()


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Normaliza nomes de colunas
    df.columns = [normalize_cell(col) if col is not None else f"coluna_{i+1}" for i, col in enumerate(df.columns)]

    # Remove colunas totalmente vazias
    df = df.dropna(axis=1, how="all")

    # Remove linhas totalmente vazias
    df = df.dropna(axis=0, how="all")

    # Strip em tudo
    df = df.map(normalize_cell) if not df.empty else df

    # Remove linhas em branco reais
    if not df.empty:
        df = df.loc[~(df.apply(lambda row: all(str(v).strip() == "" for v in row), axis=1))]

    df = df.reset_index(drop=True)
    return df


def extract_pdf_page_lines(page) -> list[str]:
    text = page.extract_text() or ""
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    return lines


def find_table_title_from_lines(lines: list[str], table_index: int) -> str:
    """
    Tenta achar um título com base em padrões comuns:
    'Tabela 1', 'Tabela 2 - ...', etc.
    Se não achar, cria nome padrão.
    """
    title_patterns = [
        r"^(tabela\s+\d+[\.: -].*)$",
        r"^(quadro\s+\d+[\.: -].*)$",
        r"^(table\s+\d+[\.: -].*)$",
    ]

    for line in lines:
        line_lower = line.lower()
        for pattern in title_patterns:
            if re.match(pattern, line_lower, flags=re.IGNORECASE):
                return line

    return f"tabela_{table_index:03d}"


def save_table_csv(df: pd.DataFrame, output_dir: Path, title: str, used_names: set) -> Path:
    filename_base = sanitize_filename(title, fallback="tabela")
    filename = filename_base
    counter = 1

    while f"{filename}.csv" in used_names:
        filename = f"{filename_base}_{counter}"
        counter += 1

    used_names.add(f"{filename}.csv")

    output_path = output_dir / f"{filename}.csv"
    df.to_csv(output_path, index=False, encoding="utf-8-sig")
    return output_path


def process_pdf_tables(pdf_path: Path, output_dir: Path) -> int:
    """
    Extrai tabelas de PDF usando Camelot.
    Também tenta identificar o título da tabela pelo texto da página.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    used_names = set()
    saved_count = 0

    # Tenta lattice primeiro; se não achar muita coisa, tenta stream
    try:
        camelot_tables = camelot.read_pdf(str(pdf_path), pages="all", flavor="lattice")
    except Exception:
        camelot_tables = []

    if not camelot_tables:
        try:
            camelot_tables = camelot.read_pdf(str(pdf_path), pages="all", flavor="stream")
        except Exception:
            camelot_tables = []

    if not camelot_tables:
        print("Nenhuma tabela identificada via Camelot no PDF.")
        return 0

    # Indexa linhas por página para tentar achar títulos
    page_lines_map = {}
    with pdfplumber.open(str(pdf_path)) as pdf:
        for page_number, page in enumerate(pdf.pages, start=1):
            page_lines_map[page_number] = extract_pdf_page_lines(page)

    for idx, table in enumerate(camelot_tables, start=1):
        df = table.df.copy()

        if df.empty:
            continue

        # Tenta usar primeira linha como cabeçalho
        if len(df) > 1:
            df.columns = df.iloc[0]
            df = df.iloc[1:].reset_index(drop=True)

        df = clean_dataframe(df)

        if df.empty or df.shape[1] == 0:
            continue

        page_number = int(table.page)
        lines = page_lines_map.get(page_number, [])
        title = find_table_title_from_lines(lines, idx)

        output_path = save_table_csv(df, output_dir, title, used_names)
        saved_count += 1

        print(f"[PDF][TABELA] Salva: {output_path.name}")
        print(f"  Título: {title}")
        print(f"  Colunas: {list(df.columns)}")
        print(f"  Linhas: {len(df)}")

    return saved_count


def get_docx_paragraphs(document: Document) -> list[str]:
    return [p.text.strip() for p in document.paragraphs if p.text.strip()]


def find_docx_table_title(paragraphs: list[str], table_index: int) -> str:
    title_patterns = [
        r"^(tabela\s+\d+[\.: -].*)$",
        r"^(quadro\s+\d+[\.: -].*)$",
        r"^(table\s+\d+[\.: -].*)$",
    ]

    for paragraph in paragraphs:
        p_lower = paragraph.lower()
        for pattern in title_patterns:
            if re.match(pattern, p_lower, flags=re.IGNORECASE):
                return paragraph

    return f"tabela_{table_index:03d}"


def docx_table_to_dataframe(table) -> pd.DataFrame:
    rows = []
    for row in table.rows:
        rows.append([cell.text.strip() for cell in row.cells])

    if not rows:
        return pd.DataFrame()

    if len(rows) == 1:
        return pd.DataFrame(rows)

    header = rows[0]
    body = rows[1:] if len(rows) > 1 else []

    df = pd.DataFrame(body, columns=header)
    df = clean_dataframe(df)
    return df


def process_docx_tables(docx_path: Path, output_dir: Path) -> int:
    """
    Extrai tabelas de DOCX.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    used_names = set()
    saved_count = 0

    document = Document(str(docx_path))
    paragraphs = get_docx_paragraphs(document)

    if not document.tables:
        print("Nenhuma tabela encontrada no DOCX.")
        return 0

    for idx, table in enumerate(document.tables, start=1):
        df = docx_table_to_dataframe(table)

        if df.empty:
            continue

        title = find_docx_table_title(paragraphs, idx)
        output_path = save_table_csv(df, output_dir, title, used_names)
        saved_count += 1

        print(f"[DOCX][TABELA] Salva: {output_path.name}")
        print(f"  Título: {title}")
        print(f"  Colunas: {list(df.columns)}")
        print(f"  Linhas: {len(df)}")

    return saved_count