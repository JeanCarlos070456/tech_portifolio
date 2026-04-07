import streamlit as st
from config import EXTERNAL_LINKS


def render_sidebar() -> None:
    with st.sidebar:
        st.markdown('<div class="sidebar-brand">Portfólio Tecnológico</div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-name">Jean Carlos Custódio</div>', unsafe_allow_html=True)
        st.markdown('<div class="sidebar-role">Saúde Digital • Dados • Geotecnologias • Software</div>', unsafe_allow_html=True)
        st.markdown("---")
        st.page_link("app.py", label="Início", icon="🏠")
        st.page_link("pages/1_Mapas.py", label="Mapas", icon="🗺️")
        st.page_link("pages/2_Tecnologias_Desenvolvidas.py", label="Tecnologias Desenvolvidas", icon="🧠")
        st.page_link("pages/3_Projetos.py", label="Projetos", icon="🚀")
        st.page_link("pages/4_Produção_Científica.py", label="Produção Científica", icon="📚")
        st.markdown("---")
        st.markdown("### Links rápidos")
        st.markdown(f"- [Currículo Lattes]({EXTERNAL_LINKS['lattes']})")
        st.markdown(f"- [GitHub]({EXTERNAL_LINKS['github']})")
        st.markdown(f"- [LinkedIn]({EXTERNAL_LINKS['linkedin']})")
        st.markdown(f"- [E-mail]({EXTERNAL_LINKS['email']})")
