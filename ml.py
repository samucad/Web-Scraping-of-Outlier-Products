import re
import psycopg2  # type: ignore
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth  # type: ignore
from bs4 import BeautifulSoup
import host
import time
import random
import sentences2 as st

tempo_espera = random.uniform(4.5, 10.7)

url = 'https://lista.mercadolivre.com.br/switch-usado'

urls = ['switch', 'ps3', 'ps4', 'xbox', 'xbox-360', 'xbox-one']

for url in urls:

    with Stealth().use_sync(sync_playwright()) as p:

        
        url = f'https://lista.mercadolivre.com.br/{url}-usado'

        browser = p.chromium.launch(channel='chrome', headless=False)
        page = browser.new_page()

        page.goto(url)

        page.wait_for_selector("li.ui-search-layout__item")

        html = page.content()

        browser.close()

        time.sleep(tempo_espera)

    soup = BeautifulSoup(html, 'lxml')

    cards = soup.find_all('li', class_='ui-search-layout__item')

    result = []

    host.table_creation()

    def parse_preco(texto):
        
        numeros = re.findall(r'\d+', texto)

        if not numeros: return 0

        reais = int(numeros[0])
        centavos = int(numeros[1]) if len(numeros) > 1 else 0
        return round(reais + (centavos/100), 2)

    for card in cards:
        nome_tag = card.find('a', class_='poly-component__title')
        preco_tag = card.find('span', class_='andes-money-amount', attrs={'aria-label': True})

        if not nome_tag or not preco_tag:
            continue

        result.append({
            'nome': nome_tag.get_text(strip=True),
            'preco': parse_preco(preco_tag.get('aria-label')),
            'url': url,
            'link': nome_tag.get('href')
        })

    final_result = st.accuracy_model(result)

    for i in final_result:
        host.adicionar_produto(i['nome'], i['preco'], i['accuracy'], i['link'])



#for r in result:
    #print(r['nome'], '-', r['preco'], '-', r['link'])
    #print()

