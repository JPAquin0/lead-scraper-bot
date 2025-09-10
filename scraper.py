# scraper.py
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# Digite sua URL aqui
URL = 'https://www.guiamais.com.br/joao-pessoa-pb/restaurantes/s-4/p-1'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
}

print("Iniciando a busca por leads...")

try:
    response = requests.get(URL, headers=HEADERS)
    response.raise_for_status() # Lança um erro se a requisição falhar
except requests.exceptions.RequestException as e:
    print(f"Erro ao acessar a página: {e}")
    exit()

soup = BeautifulSoup(response.content, 'html.parser')

cards = soup.find_all('div', class_='item')

leads = []
if not cards:
    print("Nenhum card de estabelecimento encontrado. Verifique a classe do HTML.")
else:
    print(f"{len(cards)} estabelecimentos encontrados nesta página.")

for card in cards:
    try:
        nome_tag = card.find('h2', class_='name')
        nome = nome_tag.text.strip() if nome_tag else 'N/A'
        
        telefone_tag = card.find('strong', class_='phone')
        telefone = telefone_tag.text.strip() if telefone_tag else 'N/A'

        leads.append({
            'Nome do Estabelecimento': nome,
            'Telefone': telefone
        })
        
        print(f"Lead adicionado: {nome} - {telefone}")
        
    except Exception as e:
        print(f"Erro ao processar um card: {e}")
        continue # Pula para o próximo card em caso de erro

if leads:
    df = pd.DataFrame(leads)

    nome_arquivo = 'leads.xlsx'
    df.to_excel(nome_arquivo, index=False)

    print(f"\nFeito! {len(leads)} leads foram salvos no arquivo '{nome_arquivo}'.")
else:
    print("\nNenhum lead foi extraído com sucesso.")