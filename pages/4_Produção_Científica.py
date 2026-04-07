import streamlit as st

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_link_button, render_section_title
from config import ARTIGO_LINKS, EXTERNAL_LINKS, SITE_CONFIG

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

render_section_title("Produção Científica", "Área preparada para seus artigos, publicações e produção acadêmica.")

st.markdown(
    """
    <div class="custom-card article-card">
        <div class="card-title">Publicações e artigos</div>
        <div class="card-description">
            Esta página já está pronta para centralizar artigos, resumos expandidos, trabalhos científicos,
            capítulos e demais produções. Neste momento, os botões estão com links placeholder para você trocar.
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

for artigo in ARTIGO_LINKS:
    render_link_button(artigo["label"], artigo["url"], full_width=True)

st.markdown("<br>", unsafe_allow_html=True)
render_link_button("Acessar Currículo Lattes", EXTERNAL_LINKS["lattes"], full_width=True)
