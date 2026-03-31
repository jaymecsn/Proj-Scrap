import requests
from bs4 import BeautifulSoup

page = requests.get('https://quotes.toscrape.com/')
page_data = BeautifulSoup(page.text, 'html.parser')

#teste para ver se está conectando com a página e se o BeautifulSoup está funcionando
#print(page_data.prettify()) 
#resultado do teste: ok.

all_phrases = page_data.find_all('div', class_= 'quote')
for div in all_phrases:
    '''
    resultado do teste: ok. 
    O código encontrou as divs com a classe "quote" e as imprimiu. 
    Agora, podemos extrair as informações específicas de cada frase, 
    como o texto da frase, o autor e as tags associadas.
    '''

    for div in all_phrases:
        txt = div.find('span', class_='text').text
        print(txt) 