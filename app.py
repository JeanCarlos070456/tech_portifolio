from pathlib import Path

import streamlit as st
from PIL import Image

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_link_button, render_section_title
from config import ARTIGO_LINKS, EXTERNAL_LINKS, SITE_CONFIG
from data.perfil import CURSOS, FORMACAO, HABILIDADES, HISTORICO, PERFIL, PRODUCAO_E_ATUACAO

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()

assets_dir = Path(__file__).resolve().parent / "assets"
img_perfil = Image.open(assets_dir / "perfil.png")
img_symbol = Image.open(assets_dir / "simbolo.jpg")

col1, col2 = st.columns([1.1, 2.2], gap="large")

with col1:
    st.markdown('<div class="profile-panel">', unsafe_allow_html=True)
    st.image(img_perfil, use_container_width=True)
    st.markdown(
        """
        <div class="symbol-card">
            <img src="data:image/jpg;base64,{}" />
        </div>
        """.format(__import__("base64").b64encode((assets_dir / "simbolo.jpg").read_bytes()).decode()),
        unsafe_allow_html=True,
    )
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown('<div class="hero-section">', unsafe_allow_html=True)
    st.markdown('<div class="hero-mini">PORTFÓLIO PROFISSIONAL E TECNOLÓGICO</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-title">{PERFIL["nome"]}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="hero-subtitle"><strong>{PERFIL["titulo"]}</strong><br><br>{PERFIL["resumo"]}<br><br>{PERFIL["bio_longa"]}</div>', unsafe_allow_html=True)
    render_badges(PERFIL["areas"])
    st.markdown("<br>", unsafe_allow_html=True)
    render_link_button("Acessar Currículo Lattes", EXTERNAL_LINKS["lattes"])
    render_link_button("GitHub", EXTERNAL_LINKS["github"])
    render_link_button("LinkedIn", EXTERNAL_LINKS["linkedin"])
    render_link_button("E-mail", EXTERNAL_LINKS["email"])
    st.markdown("<br>", unsafe_allow_html=True)
    for artigo in ARTIGO_LINKS:
        render_link_button(artigo["label"], artigo["url"])
    st.markdown("</div>", unsafe_allow_html=True)

render_section_title("Visão Geral", "Atuação em saúde digital, dados, território e desenvolvimento de soluções aplicadas.")
metric_cols = st.columns(4)
metrics = [
    ("Áreas centrais", "4+"),
    ("Formações", str(len(FORMACAO))),
    ("Cursos destacados", str(len(CURSOS))),
    ("Frentes de atuação", "Saúde • Dados • Software"),
]
for col, (label, value) in zip(metric_cols, metrics):
    with col:
        st.markdown(f'<div class="metric-box"><div class="metric-label">{label}</div><div class="metric-value">{value}</div></div>', unsafe_allow_html=True)

left, right = st.columns([1.1, 1.2], gap="large")

with left:
    render_section_title("Formação Acadêmica")
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("<ul class='info-list'>" + "".join([f"<li>{item}</li>" for item in FORMACAO]) + "</ul>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    render_section_title("Habilidades e Interesses")
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    render_badges(HABILIDADES)
    st.markdown("</div>", unsafe_allow_html=True)

    render_section_title("Cursos")
    st.markdown('<div class="custom-card">', unsafe_allow_html=True)
    st.markdown("<ul class='info-list'>" + "".join([f"<li>{item}</li>" for item in CURSOS]) + "</ul>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    render_section_title("Histórico Profissional")
    for item in HISTORICO:
        bullets = "".join([f"<li>{desc}</li>" for desc in item["descricao"]])
        st.markdown(
            f"""
            <div class="custom-card project-card">
                <div class="card-title">{item['titulo']}</div>
                <div class="card-description"><ul class='info-list'>{bullets}</ul></div>
            </div>
            """,
            unsafe_allow_html=True,
        )

render_section_title("Pesquisa, Extensão e Atuação Científica")
col_a, col_b = st.columns([1.25, 0.95], gap="large")

with col_a:
    st.markdown('<div class="custom-card article-card">', unsafe_allow_html=True)
    st.markdown("<ul class='info-list'>" + "".join([f"<li>{item}</li>" for item in PRODUCAO_E_ATUACAO]) + "</ul>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

with col_b:
    st.markdown(
        f"""
        <div class="custom-card tech-card">
            <div class="card-title">Contato</div>
            <div class="card-description">
                <ul class="info-list">
                    <li><strong>Telefone:</strong> {PERFIL['contatos']['telefone']}</li>
                    <li><strong>E-mail:</strong> {PERFIL['contatos']['email']}</li>
                    <li><strong>LinkedIn:</strong> {PERFIL['contatos']['linkedin']}</li>
                    <li><strong>GitHub:</strong> {PERFIL['contatos']['github']}</li>
                </ul>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.caption("Projeto pronto para evolução: basta substituir os links placeholder pelos links reais de artigos, mapas e projetos.")
