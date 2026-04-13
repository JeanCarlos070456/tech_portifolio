from pathlib import Path
from PIL import Image

BASE_DIR = Path(__file__).resolve().parent
PAGE_ICON = Image.open(BASE_DIR / "assets" / "simbolo_vazado.png")

SITE_CONFIG = {
    "page_title": "Jean Carlos | Portfólio Tecnológico",
    "page_icon": PAGE_ICON,
    "layout": "wide",
    "initial_sidebar_state": "expanded",
}

EXTERNAL_LINKS = {
    "lattes": "http://lattes.cnpq.br/8997118153343875",
    "github": "https://github.com/JeanCarlos070456",
    "linkedin": "https://www.linkedin.com/in/jean-carlos-580685132/overlay/contact-info/",
    "email": "mailto:jeancarloscustodio0@gmail.com",
}

ARTIGO_LINKS = [
    {
        "label": "Confiabilidade, validade e pertinência na pesquisa científica: testando os limites da cultura metodológica vigente - Revista Contibuciones A Las Sociales",
        "url": "https://ojs.revistacontribuciones.com/ojs/index.php/clcs/article/view/11967",
    },
    {
        "label": "A Estratégia De Métodos Mistos Integrativos E Suas Aplicações Na Pesquisa Social Em Saúde: Promessas, Armadilhas E Realidades - Journal of Business and Management",
        "url": "https://www.iosrjournals.org/iosr-jbm/papers/Vol26-issue9/Ser-5/I2609056573.pdf",
    },
    {
        "label": "V CONGRESSO INTERNACIONAL DE SAÚDE PÚBLICA DO DELTA DO PARNAÍBA, 2024, Luiz Correia. V CONGRESSO INTERNACIONAL DE SAÚDE PÚBLICA DO DELTA DO PARNAÍBA. Piauí: Editora Pasteur, 2023. p. 1-103.",
        "url": "https://editorapasteur.com.br/publicacoes/?isbn=978-65-6029-093-8",
    },
]