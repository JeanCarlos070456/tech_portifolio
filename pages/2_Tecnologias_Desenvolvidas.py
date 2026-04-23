from pathlib import Path
import base64

import streamlit as st

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_section_title
from config import SITE_CONFIG
from data.tecnologias import TECNOLOGIAS

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

TECH_SYSTEM_URL = "https://sistemadequalidadedoar.streamlit.app"
PREVIEW_IMAGE_NAME = "qualidade_ar.png"


def render_clickable_image(
    image_path: Path,
    target_url: str,
    alt_text: str = "Preview do sistema",
) -> None:
    if not image_path.exists():
        st.warning(f"Imagem não encontrada em assets/: {image_path.name}")
        return

    image_base64 = base64.b64encode(image_path.read_bytes()).decode()
    suffix = image_path.suffix.lower().replace(".", "")
    if suffix == "jpg":
        suffix = "jpeg"

    st.markdown(
        f"""
        <a href="{target_url}" target="_blank" class="preview-link">
            <img
                src="data:image/{suffix};base64,{image_base64}"
                alt="{alt_text}"
                class="tech-preview-image"
            />
        </a>
        """,
        unsafe_allow_html=True,
    )


BASE_DIR = Path(__file__).resolve().parents[1]


def resolve_example_file(filename: str) -> Path | None:
    """
    Procura os arquivos do sistema extract data em alguns locais possíveis.
    Prioridade:
    1) raiz do projeto
    2) pasta system_extract_data/
    3) pasta assets/system_extract_data/
    """
    candidates = [
        BASE_DIR / filename,
        BASE_DIR / "system_extract_data" / filename,
        BASE_DIR / "assets" / "system_extract_data" / filename,
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    return None


def read_text_file(filename: str) -> str | None:
    file_path = resolve_example_file(filename)
    if file_path is None:
        return None

    try:
        return file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return file_path.read_text(encoding="latin-1")


def render_code_expander(title: str, filename: str, language: str = "python") -> None:
    content = read_text_file(filename)

    with st.expander(title, expanded=False):
        if content is None:
            st.warning(
                f"Arquivo não encontrado: {filename}. "
                f"Coloque-o na raiz do projeto, em system_extract_data/ "
                f"ou em assets/system_extract_data/."
            )
        else:
            if filename.lower().endswith(".md"):
                st.markdown(content)
            else:
                st.code(content, language=language)


def render_extract_data_system() -> None:
    st.markdown(
        """
        <div class="custom-card tech-preview-card">
            <div class="tech-label">SISTEMA DE EXTRAÇÃO DOCUMENTAL</div>
            <div class="card-title">Sistema de Coleta e Extração de Dados em PDF e DOCX</div>
            <div class="card-description">
                Solução desenvolvida para receber documentos e automatizar a extração de tabelas,
                imagens e gráficos, facilitando fluxos de raspagem, estruturação e reaproveitamento
                de dados em arquivos técnicos. O sistema lê documentos PDF e Word, extrai tabelas
                para CSV e salva imagens/gráficos em PNG para posterior análise.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_badges(
        [
            "Python",
            "Processamento de Documentos",
            "PDF",
            "DOCX",
            "Camelot",
            "pdfplumber",
            "PyMuPDF",
            "python-docx",
            "Extração de Tabelas",
            "Extração de Imagens",
        ]
    )

    st.markdown(
        """
        <div class="embed-note">
            Abaixo estão os arquivos principais do sistema, apresentados como documentação técnica
            e transparência de implementação. O README aparece como texto e os arquivos-fonte são
            exibidos em expanders com o código completo.
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_code_expander("README.md", "README.md", language="markdown")
    render_code_expander("extract_data.py", "extract_data.py", language="python")
    render_code_expander("data_table.py", "data_table.py", language="python")
    render_code_expander("data_image.py", "data_image.py", language="python")
    render_code_expander("requirements.txt", "requirements.txt", language="text")

    st.markdown("<div class='tech-spacer'></div>", unsafe_allow_html=True)


render_section_title(
    "Tecnologias Desenvolvidas",
    "Competências organizadas por blocos de aplicação, com foco em saúde digital, dados, software e soluções tecnológicas aplicadas.",
)

# st.markdown(
#     """
#     <div class="custom-card tech-intro-card">
#         <div class="card-title">Tecnologia aplicada à entrega</div>
#         <div class="card-description">
#             Esta seção apresenta competências organizadas por eixos de desenvolvimento, análise,
#             geotecnologias, visualização e inteligência aplicada à saúde. A proposta não é apenas listar
#             ferramentas, mas demonstrar capacidades reais de construção de soluções digitais, sistemas
#             analíticos, painéis e produtos voltados ao apoio à gestão e ao território.
#         </div>
#     </div>
#     """,
#     unsafe_allow_html=True,
# )

for bloco in TECNOLOGIAS:
    st.markdown(
        f"""
        <div class="custom-card tech-showcase-card">
            <div class="tech-label">EIXO TECNOLÓGICO</div>
            <div class="card-title">{bloco['categoria']}</div>
            <div class="card-description">{bloco['descricao']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_badges(bloco["itens"])

    if bloco["categoria"].strip().lower() == "linguagens e desenvolvimento":
        st.markdown("<div class='tech-spacer'></div>", unsafe_allow_html=True)
        render_extract_data_system()

    st.markdown("<div class='tech-spacer'></div>", unsafe_allow_html=True)

st.markdown("<hr class='hr-soft'>", unsafe_allow_html=True)

render_section_title(
    "Sistema de Análise de Qualidade do Ar - Santa Luzia (DF)",
    "Sistema utilizado para monitorar e avaliar dados de temperatura, umidade e radiação, com uso do equipamento Data Logger HOBO MX1102A, instalado no território de Santa Luzia, no Distrito Federal. O sistema foi desenvolvido em Streamlit com Python para análise de dados, visualização e monitoramento operacional.",
)

st.markdown(
    """
    <div class="custom-card tech-preview-card">
        <div class="tech-label">SISTEMA EM DESTAQUE</div>
        <div class="card-title">Painel Analítico Integrado</div>
        <div class="card-description">
            O sistema permite visualização em formato de painel e mapa, além da exportação da análise em
            PDF para compartilhamento da informação. Também pode integrar múltiplos data loggers em um
            sistema unificado, vinculando automaticamente os arquivos exportados do equipamento aos
            painéis analíticos e espaciais, considerando a latitude e longitude do local de instalação.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

render_badges(
    [
        "Python",
        "Streamlit",
        "Análise de Dados",
        "Saúde Digital",
        "Geoprocessamento de Dados",
    ]
)

st.markdown(
    """
    <div class="embed-note">
        Clique na imagem abaixo para abrir o sistema.
    </div>
    """,
    unsafe_allow_html=True,
)

preview_img = BASE_DIR / "assets" / PREVIEW_IMAGE_NAME

render_clickable_image(
    preview_img,
    TECH_SYSTEM_URL,
    alt_text="Sistema de análise de qualidade do ar",
)

st.markdown(
    """
    <div class="custom-card tech-card">
        <div class="card-title">Possíveis aplicações desta base tecnológica</div>
        <div class="card-description">
            <ul class="info-list">
                <li>Desenvolvimento de dashboards analíticos e painéis de gestão</li>
                <li>Protótipos para saúde digital</li>
                <li>Sistemas de apoio territorial e georreferenciamento</li>
                <li>Visualização de indicadores e monitoramento operacional</li>
                <li>Integração com Django, APIs, bancos de dados e serviços geográficos</li>
            </ul>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)