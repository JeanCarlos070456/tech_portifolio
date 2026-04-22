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

# Coloque aqui o link real do seu sistema
TECH_SYSTEM_URL = "https://SEU-LINK-AQUI.streamlit.app/"

# Coloque a imagem preview do sistema dentro de assets/
PREVIEW_IMAGE_NAME = "qualidade_ar.png"


def render_clickable_image(image_path: Path, target_url: str, alt_text: str = "Preview do sistema") -> None:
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


render_section_title(
    "Tecnologias Desenvolvidas",
    "Competências organizadas por blocos de aplicação, com foco em saúde digital, dados, software e soluções tecnológicas aplicadas."
)

st.markdown(
    """
    <div class="custom-card tech-intro-card">
        <div class="card-title">Tecnologia aplicada à entrega</div>
        <div class="card-description">
            Esta seção apresenta competências organizadas por eixos de desenvolvimento, análise,
            geotecnologias, visualização e inteligência aplicada à saúde. A proposta não é apenas listar
            ferramentas, mas demonstrar capacidades reais de construção de soluções digitais, sistemas
            analíticos, painéis e produtos voltados ao apoio à gestão e ao território.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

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
    st.markdown("<div class='tech-spacer'></div>", unsafe_allow_html=True)

st.markdown("<hr class='hr-soft'>", unsafe_allow_html=True)

render_section_title(
    "Sistema de Análise de Qualidade do Ar - Santa Luzia (DF)",
    "Sistema utilizado para monitorar e avaliar a qualidade dos dados de temperatura, umidade e radiação, utilizando o equipalemnto data Log modelo: HOBO MX1102A, instalado no território de Santa Luzia, região administrativa do Distrito Federal. O sistema é desenvolvido em Streamlit e utiliza Python para análise de dados, visualização e monitoramento operacional."
)

st.markdown(
    """
    <div class="custom-card tech-preview-card">
        <div class="tech-label">SISTEMA EM DESTAQUE</div>
        <div class="card-title">Painel Analítico Integrado</div>
        <div class="card-description">
            Com a possibilidade de visualização tanto de painel quanto de mapa, o sistema análitico de qualidade do ar pode eportar sua an[alise já em formato pdf pronto para o compartilhamento da informação. Podendo integrar vários data log em um sistema integrado onde ao exportar os arquivos do aparelho já vincula aos paineis analiticos e espaciais, levando em consideração a latitude e a longitude d eonde o aparelho foi colocado.]
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

render_badges(["Python", "Streamlit", "Análise de Dados", "Saúde Digital", "Geoprocessamento de dados"])

st.markdown(
    """
    <div class="embed-note">
        Clique na imagem abaixo para abrir o sistema...
    </div>
    """,
    unsafe_allow_html=True,
)

base_dir = Path(__file__).resolve().parents[1]
preview_img = base_dir / "assets" / PREVIEW_IMAGE_NAME

render_clickable_image(
    preview_img,
    TECH_SYSTEM_URL,
    alt_text="Painel analítico integrado",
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