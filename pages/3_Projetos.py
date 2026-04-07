import streamlit as st

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_link_button, render_section_title
from config import SITE_CONFIG
from data.projetos import PROJETOS

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

render_section_title("Projetos", "Projetos com foco em automação, gestão, saúde digital, pesquisa aplicada e apoio à tomada de decisão.")

for projeto in PROJETOS:
    st.markdown(
        f"""
        <div class="custom-card project-card">
            <div class="card-title">{projeto['nome']}</div>
            <div class="card-description">{projeto['descricao']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_badges(projeto["stack"])
    render_link_button("Acessar projeto", projeto["link"])
    st.markdown("---")
