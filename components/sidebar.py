from pathlib import Path
import base64

import streamlit as st
from config import EXTERNAL_LINKS


def get_sidebar_symbol_base64() -> str:
    assets_dir = Path(__file__).resolve().parents[1] / "assets"
    symbol_path = assets_dir / "simbolo_vazado.png"

    if not symbol_path.exists():
        return ""

    return base64.b64encode(symbol_path.read_bytes()).decode()


def render_sidebar() -> None:
    symbol_base64 = get_sidebar_symbol_base64()

    with st.sidebar:
        if symbol_base64:
            st.markdown(
                f"""
                <div class="sidebar-top-wrap">
                    <div class="sidebar-symbol-floating">
                        <img src="data:image/png;base64,{symbol_base64}" alt="Símbolo Sanitarista Digital" />
                    </div>
                    <div class="sidebar-brand">Portfólio Tecnológico</div>
                    <div class="sidebar-name">Jean Carlos Custódio</div>
                    <div class="sidebar-role">Saúde Digital • Dados • Geotecnologias • Software</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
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