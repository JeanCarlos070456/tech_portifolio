import io
import re
import unicodedata
from pathlib import Path

import fitz  # PyMuPDF
from PIL import Image
from docx import Document


def sanitize_filename(text: str, fallback: str = "imagem") -> str:
    if not text:
        return fallback

    text = str(text).strip()
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[-\s]+", "_", text).strip("_")

    return text[:120] if text else fallback


def find_image_title_in_text_blocks(text: str, image_index: int) -> str:
    """
    Tenta achar legendas/títulos comuns:
    'Figura 1', 'Gráfico 2', 'Imagem 3', etc.
    """
    lines = [line.strip() for line in text.split("\n") if line.strip()]

    patterns = [
        r"^(figura\s+\d+[\.: -].*)$",
        r"^(grafico\s+\d+[\.: -].*)$",
        r"^(gráfico\s+\d+[\.: -].*)$",
        r"^(imagem\s+\d+[\.: -].*)$",
        r"^(image\s+\d+[\.: -].*)$",
        r"^(figure\s+\d+[\.: -].*)$",
    ]

    for line in lines:
        line_lower = line.lower()
        for pattern in patterns:
            if re.match(pattern, line_lower, flags=re.IGNORECASE):
                return line

    return f"imagem_{image_index:03d}"


def save_pil_image(image: Image.Image, output_dir: Path, title: str, used_names: set) -> Path:
    filename_base = sanitize_filename(title, fallback="imagem")
    filename = filename_base
    counter = 1

    while f"{filename}.png" in used_names:
        filename = f"{filename_base}_{counter}"
        counter += 1

    used_names.add(f"{filename}.png")

    output_path = output_dir / f"{filename}.png"
    image.save(output_path, format="PNG")
    return output_path


def process_pdf_images(pdf_path: Path, output_dir: Path) -> int:
    """
    Extrai imagens de PDF com PyMuPDF.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    used_names = set()
    saved_count = 0

    doc = fitz.open(str(pdf_path))

    for page_index in range(len(doc)):
        page = doc[page_index]
        page_text = page.get_text("text")
        image_list = page.get_images(full=True)

        if not image_list:
            continue

        for img_idx, img in enumerate(image_list, start=1):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]

            try:
                image = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            except Exception:
                continue

            title = find_image_title_in_text_blocks(page_text, saved_count + 1)
            output_path = save_pil_image(image, output_dir, title, used_names)
            saved_count += 1

            print(f"[PDF][IMAGEM] Salva: {output_path.name}")
            print(f"  Título: {title}")

    doc.close()
    return saved_count


def process_docx_images(docx_path: Path, output_dir: Path) -> int:
    """
    Extrai imagens embutidas em DOCX.
    Observação: DOCX não guarda sempre um 'título' claro da imagem.
    Então tentamos usar legenda textual do documento, mas pode cair no fallback.
    """
    output_dir.mkdir(parents=True, exist_ok=True)
    used_names = set()
    saved_count = 0

    document = Document(str(docx_path))
    paragraphs = [p.text.strip() for p in document.paragraphs if p.text.strip()]

    possible_titles = []
    patterns = [
        r"^(figura\s+\d+[\.: -].*)$",
        r"^(grafico\s+\d+[\.: -].*)$",
        r"^(gráfico\s+\d+[\.: -].*)$",
        r"^(imagem\s+\d+[\.: -].*)$",
        r"^(figure\s+\d+[\.: -].*)$",
    ]

    for paragraph in paragraphs:
        for pattern in patterns:
            if re.match(pattern, paragraph.lower(), flags=re.IGNORECASE):
                possible_titles.append(paragraph)

    rels = document.part.rels
    for rel in rels.values():
        if "image" not in rel.target_ref:
            continue

        image_data = rel.target_part.blob

        try:
            image = Image.open(io.BytesIO(image_data)).convert("RGB")
        except Exception:
            continue

        title = possible_titles[saved_count] if saved_count < len(possible_titles) else f"imagem_{saved_count + 1:03d}"
        output_path = save_pil_image(image, output_dir, title, used_names)
        saved_count += 1

        print(f"[DOCX][IMAGEM] Salva: {output_path.name}")
        print(f"  Título: {title}")

    return saved_count