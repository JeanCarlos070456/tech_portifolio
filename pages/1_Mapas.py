from pathlib import Path

import streamlit as st
import folium
from folium.plugins import MarkerCluster
from streamlit_folium import st_folium

from components.sidebar import render_sidebar
from components.style import load_css
from components.ui import render_badges, render_link_button, render_section_title
from config import SITE_CONFIG
from data.mapas import MAPAS

st.set_page_config(**SITE_CONFIG)
load_css()
render_sidebar()


def render_static_map_card(image_path: Path, title: str, description: str) -> None:
    st.markdown('<div class="custom-card static-map-card">', unsafe_allow_html=True)
    st.markdown(f'<div class="card-title">{title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="card-description">{description}</div>', unsafe_allow_html=True)

    if image_path.exists():
        st.image(str(image_path), width="stretch")
    else:
        st.warning(f"Imagem não encontrada: {image_path.name}")

    st.markdown("</div>", unsafe_allow_html=True)


render_section_title(
    "Mapas",
    "Vitrine de mapas interativos, soluções geográficas e sistemas territoriais aplicados à saúde."
)

st.markdown('<div class="maps-grid">', unsafe_allow_html=True)

for mapa in MAPAS:
    st.markdown(
        f"""
        <div class="custom-card map-showcase-card">
            <div class="map-label">MAPA / SOLUÇÃO TERRITORIAL</div>
            <div class="card-title">{mapa['nome']}</div>
            <div class="card-description">{mapa['descricao']}</div>
            <div class="map-status-box">
                <strong>Status e contexto:</strong><br>
                {mapa['status']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    render_badges(mapa["stack"])
    render_link_button("Acessar mapa", mapa["link"], full_width=True)
    st.markdown("<div class='map-spacer'></div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<hr class='hr-soft'>", unsafe_allow_html=True)

render_section_title(
    "Mapa Modelo",
    "Modelo interativo ao desenvolvimento de soluções geográficas em Python, Streamlit e Folium aplicados à saúde digital."
)

st.markdown(
    """
    <div class="demo-map-note">
        Este mapa é um modelo demonstrativo de recursos técnicos aplicáveis ao desenvolvimento de
        soluções em geotecnologias, vigilância em saúde, localização de serviços, monitoramento
        territorial e sistemas webGIS.
    </div>
    """,
    unsafe_allow_html=True,
)

# Centro inicial no Distrito Federal
mapa_demo = folium.Map(
    location=[-15.793889, -47.882778],
    zoom_start=11,
    control_scale=True,
    tiles="CartoDB positron",
)

# Pontos demonstrativos
pontos_demo = [
    {
        "nome": "UBS Modelo",
        "tipo": "Atenção Primária",
        "coords": [-15.810, -48.100],
        "descricao": "Exemplo de unidade com popup detalhado, útil para sistemas de localização e apoio territorial.",
        "cor": "green",
    },
    {
        "nome": "UPA Modelo",
        "tipo": "Urgência",
        "coords": [-15.780, -47.930],
        "descricao": "Exemplo de ponto assistencial com integração possível com filtros, indicadores e rotas.",
        "cor": "red",
    },
    {
        "nome": "Hospital Modelo",
        "tipo": "Alta Complexidade",
        "coords": [-15.750, -47.880],
        "descricao": "Exemplo de hospital de referência para soluções com georreferenciamento em saúde.",
        "cor": "blue",
    },
    {
        "nome": "Ponto de Vigilância Modelo",
        "tipo": "Monitoramento",
        "coords": [-15.840, -47.950],
        "descricao": "Exemplo de ponto analítico voltado à vigilância epidemiológica e monitoramento territorial.",
        "cor": "orange",
    },
]

cluster = MarkerCluster(name="Pontos estratégicos")
cluster.add_to(mapa_demo)

for ponto in pontos_demo:
    popup_html = f"""
    <div style="width: 260px;">
        <h4 style="margin: 0 0 8px 0;">{ponto['nome']}</h4>
        <p style="margin: 0 0 6px 0;"><strong>Tipo:</strong> {ponto['tipo']}</p>
        <p style="margin: 0;">{ponto['descricao']}</p>
    </div>
    """

    folium.Marker(
        location=ponto["coords"],
        popup=folium.Popup(popup_html, max_width=300),
        tooltip=ponto["nome"],
        icon=folium.Icon(color=ponto["cor"], icon="info-sign"),
    ).add_to(cluster)

# Área de cobertura simulada
folium.Circle(
    location=[-15.810, -48.100],
    radius=2500,
    popup="Área de cobertura simulada",
    tooltip="Cobertura territorial",
    color="#026999",
    fill=True,
    fill_color="#19BCBF",
    fill_opacity=0.15,
    weight=2,
).add_to(mapa_demo)

# Camadas base extras
folium.TileLayer("OpenStreetMap", name="OpenStreetMap").add_to(mapa_demo)
folium.TileLayer("CartoDB dark_matter", name="Dark").add_to(mapa_demo)

# Controle de camadas
folium.LayerControl(collapsed=False).add_to(mapa_demo)

# Renderização no Streamlit
st_folium(
    mapa_demo,
    width="stretch",
    height=560,
    returned_objects=[],
)

st.markdown(
    """
    <div class="custom-card tech-card">
        <div class="card-title">Capacidades demonstradas neste modelo</div>
        <div class="card-description">
            <ul class="info-list">
                <li>Mapa interativo com múltiplas camadas base</li>
                <li>Marcadores com popup e tooltip</li>
                <li>Agrupamento de pontos com cluster</li>
                <li>Simulação de cobertura territorial com raio</li>
                <li>Estrutura pronta para filtros, GeoJSON, WMS, WFS e integração com banco de dados</li>
                <li>Base aplicável em projetos com Streamlit e adaptável para Django com Leaflet, Folium ou APIs geográficas</li>
            </ul>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<hr class='hr-soft'>", unsafe_allow_html=True)

# Caminho da pasta de mapas estáticos
base_dir = Path(__file__).resolve().parents[1]
map_dir = base_dir / "map"

render_section_title(
    "Mapas Analíticos Estáticos",
    "Mapas produzidos para análise territorial, ambiental e comparação espacial aplicada à saúde."
)

render_static_map_card(
    map_dir / "cobertura_arbonea.png",
    "Cobertura Arbórea",
    "Mapa utilizado para comparar a cobertura de vegetação entre o Sol Nascente e o Plano Piloto, em uma análise de saúde ambiental voltada à comparação entre populações e território."
)

render_static_map_card(
    map_dir / "quilombo_mesquita.png",
    "Área de Cobertura do Território Quilombola de Mesquita",
    "Mapa da área de cobertura do território quilombola de Quilombo Mesquita, localizado em Cidade Ocidental."
)

render_static_map_card(
    map_dir / "hipsometria.png",
    "Hipsometria do Território Quilombo Mesquita",
    "Mapa hipsométrico do território Quilombo Mesquita, voltado à leitura das variações altimétricas e interpretação territorial."
)

st.markdown("<hr class='hr-soft'>", unsafe_allow_html=True)

render_section_title(
    "Mapas Epidemiológicos",
    "Mapas temáticos voltados à leitura de distribuição espacial de eventos e indicadores em saúde."
)

render_static_map_card(
    map_dir / "mapa_obitos.png",
    "Óbitos por Ano de Processamento em 2025",
    "Mapa de óbitos por ano de processamento em 2025 nos municípios de Luziânia, Cristalina, Valparaíso de Goiás, Cidade Ocidental e Quilombo Mesquita. Dados fornecidos pelo TABNET/DATASUS em 28/04/2025."
)

render_static_map_card(
    map_dir / "Taxa_de_incidencia_2023.png",
    "Incidência de Sífilis Congênita em 2023",
    "Mapa de incidência de sífilis congênita em 2023 no Rio Grande do Sul, Brasil. Dados fornecidos pelo Ministério da Saúde."
)