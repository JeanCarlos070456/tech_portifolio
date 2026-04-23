# Sistema de Extração de Tabelas e Imagens de Documentos

Este projeto foi desenvolvido para:

- Ler arquivos colocados na pasta `upload/`
- Suportar arquivos:
  - PDF (`.pdf`)
  - Word (`.docx`)
- Extrair:
  - tabelas
  - imagens/gráficos
- Salvar:
  - tabelas em CSV na pasta `data/`
  - imagens em PNG na pasta `image/`

---

## Estrutura do projeto

```bash
projeto/
│
├── extract_data.py
├── data_table.py
├── data_image.py
├── requirements.txt
├── README.md
│
├── upload/
├── data/
└── image/