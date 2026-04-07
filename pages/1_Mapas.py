import streamlit as st

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_link_button, render_section_title
from config import SITE_CONFIG
from data.mapas import MAPAS

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

render_section_title("Mapas", "Vitrine de mapas interativos, soluções geográficas e sistemas territoriais aplicados à saúde.")

for mapa in MAPAS:
    st.markdown(
        f"""
        <div class="custom-card map-card">
            <div class="card-title">{mapa['nome']}</div>
            <div class="card-description">{mapa['descricao']}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    render_badges(mapa["stack"])
    render_link_button("Acessar mapa", mapa["link"])
    st.caption(mapa["status"])
    st.markdown("---")
