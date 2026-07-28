import re
from unittest import result
import playwright_stealth
import psycopg2  # type: ignore
from playwright.sync_api import sync_playwright
from playwright_stealth import Stealth  # type: ignore
from bs4 import BeautifulSoup
import host
import time
import random
import sentences2 as st

tempo_espera = random.uniform(4.5, 10.7)

url = f'https://shopee.com.br/search?keyword=switch%20usado'

urls = ['switch', 'ps3', 'ps4', 'xbox', 'xbox-360', 'xbox-one']

for url in urls:
    with sync_playwright() as p:
        
        url = f'https://shopee.com.br/search?keyword={url}%20usado'

        context = p.chromium.launch_persistent_context(
            "./perfil_chrome",
            channel="chrome",
            headless=False,
            args=["--disable-blink-features=AutomationControlled"]
        )
        page = context.pages[0]
        
        # O código agora roda direto, protegido nativamente pelo contexto persistente do Chrome
        page.goto(url, wait_until="domcontentloaded", timeout=20000)

        # Se o botão de idioma aparecer, clica nele
        try:
            page.get_by_role('button', name='Português (BR)').click()
        except Exception:
            pass # Se não aparecer o modal de idioma, segue em frente

        page.wait_for_selector('span.truncate', timeout=15000)
        html = page.content()
            
        context.close()


        #time.sleep(tempo_espera)

    
    bs4 = BeautifulSoup(html, 'lxml')

    cards = bs4.find_all('span', class_=['truncate text-base/5 font-medium'])
    name = bs4.find_all('li', class_=['col-xs-2-4 shopee-search-item-result__item data-sqe="item'])
    
    print(name)


'''    for i in cards:
        results.append({
            'nome':,
            'preco'i.get_text(strip=True):
            'url':
            'link'
        })'''