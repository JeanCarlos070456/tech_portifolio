from pathlib import Path
import base64
import streamlit as st


def load_css() -> None:
    base_dir = Path(__file__).resolve().parents[1]
    css_path = base_dir / "assets" / "style.css"
    bg_path = base_dir / "assets" / "simbolo_vazado.png"

    css = css_path.read_text(encoding="utf-8")

    if bg_path.exists():
        bg_base64 = base64.b64encode(bg_path.read_bytes()).decode()
        css = css.replace("__BG_SYMBOL__", bg_base64)

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)