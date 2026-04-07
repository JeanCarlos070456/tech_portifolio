import streamlit as st

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_section_title
from config import SITE_CONFIG
from data.tecnologias import TECNOLOGIAS

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

render_section_title("Tecnologias Desenvolvidas", "Competências organizadas por blocos de aplicação, com foco em saúde digital, dados e software.")

for bloco in TECNOLOGIAS:
    st.markdown(
        f"""
        <div class="custom-card tech-card">
            <div class="card-title">{bloco['categoria']}</div>
            <div class="card-description">{bloco['descricao']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_badges(bloco["itens"])
    st.markdown("---")
