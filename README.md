# 🤖 Lead Scraper & Outreach Bot

Este projeto é um bot de automação desenvolvido em Python que realiza a raspagem de dados (web scraping) de um site de diretório para coletar leads de negócios. As informações coletadas (nome do estabelecimento, telefone, etc.) são salvas automaticamente em uma planilha Excel.

## ✨ Funcionalidades

- Acessa uma URL de um diretório de negócios.
- Extrai informações de contato de todos os estabelecimentos listados na página.
- Salva os dados de forma organizada em um arquivo `.xlsx`.
- Simula um navegador para evitar bloqueios simples.

## 🛠️ Tecnologias Utilizadas

- Python
- Requests
- BeautifulSoup4
- Pandas

## 🚀 Como Executar

2. Crie e ative um ambiente virtual: `python -m venv venv` e `source venv/bin/activate`
3. Instale as dependências: `pip install -r requirements.txt`
4. Execute o script: `python scraper.py`
5. O arquivo `leads.xlsx` será criado na pasta do projeto.
