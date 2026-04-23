import shutil
from pathlib import Path

from data_table import (
    ensure_directories,
    process_pdf_tables,
    process_docx_tables,
)
from data_image import (
    process_pdf_images,
    process_docx_images,
)


BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "upload"
DATA_DIR = BASE_DIR / "data"
IMAGE_DIR = BASE_DIR / "image"


def get_first_supported_file(upload_dir: Path) -> Path | None:
    """
    Retorna o primeiro arquivo suportado encontrado na pasta upload/.
    Suporta: .pdf, .docx
    """
    supported_extensions = {".pdf", ".docx"}

    if not upload_dir.exists():
        upload_dir.mkdir(parents=True, exist_ok=True)
        return None

    files = [f for f in upload_dir.iterdir() if f.is_file() and f.suffix.lower() in supported_extensions]
    files.sort(key=lambda x: x.name.lower())

    return files[0] if files else None


def clean_output_dirs():
    """
    Opcional: limpa arquivos antigos das pastas data/ e image/
    antes de uma nova execução.
    """
    for directory in [DATA_DIR, IMAGE_DIR]:
        directory.mkdir(parents=True, exist_ok=True)
        for item in directory.iterdir():
            if item.is_file():
                item.unlink()
            elif item.is_dir():
                shutil.rmtree(item)


def main():
    ensure_directories()

    input_file = get_first_supported_file(UPLOAD_DIR)

    if not input_file:
        print("Nenhum arquivo .pdf ou .docx encontrado em upload/")
        return

    print(f"Arquivo encontrado: {input_file.name}")
    print("Iniciando extração...")

    # Se quiser limpar saídas antigas a cada execução, deixe ativado:
    # clean_output_dirs()

    suffix = input_file.suffix.lower()

    total_tables = 0
    total_images = 0

    try:
        if suffix == ".pdf":
            total_tables = process_pdf_tables(input_file, DATA_DIR)
            total_images = process_pdf_images(input_file, IMAGE_DIR)

        elif suffix == ".docx":
            total_tables = process_docx_tables(input_file, DATA_DIR)
            total_images = process_docx_images(input_file, IMAGE_DIR)

        else:
            print(f"Formato não suportado: {suffix}")
            return

        print("\nProcessamento concluído com sucesso.")
        print(f"Tabelas extraídas: {total_tables}")
        print(f"Imagens extraídas: {total_images}")
        print(f"CSV salvos em: {DATA_DIR}")
        print(f"Imagens salvas em: {IMAGE_DIR}")

    except Exception as exc:
        print(f"Erro durante o processamento: {exc}")
        raise


if __name__ == "__main__":
    main()