from selenium import webdriver
from bs4 import BeautifulSoup
from datetime import datetime
import time
import csv
import re




href_list = []
link = []
new_list = []
num_page = 1
n_line = 0
driver = webdriver.Chrome()

with open('url_finan.txt','r') as file:
    link=file.readlines()



def html_to_csv (n_line):
    data = []

    driver.get(link[n_line])
    html_content = driver.page_source
    
    soup = BeautifulSoup(html_content, 'html.parser')    
    time.sleep(1)
    

    if n_line == 0:
        with open('scrapped.csv', "a", newline="") as f:
            f.truncate(0)
            writer = csv.writer(f)
            writer.writerow(["valor base", "valor abertura","lance atual","inicio do leilão","fim do leilão","tipo","subtipo","tipologia","área privativa","área dependente","área total","distrito","conselho","freguesia","link",'modalidade de venda'])
    

    preco_base = (soup.find('th', class_ = 'top left').text) .split()
    print(preco_base[11])


    fim_leilao = (soup.find_all('span', class_ = 'info-element-text'))
    if len((fim_leilao[12].text).split()) <= 3:
        fim_leilao = (((fim_leilao[12].text).split())[0])
    else:
        fim_leilao = (((fim_leilao[13].text).split())[0])

    # Convert the input date string to a datetime object
    date_obj = datetime.strptime(fim_leilao, '%Y-%m-%d')

    # Format the datetime object as a string in 'DD/MM/YYYY' format
    fim_leilao = date_obj.strftime('%d/%m/%Y')

    print(fim_leilao)

    text = (soup.find('span', style='FONT-FAMILY: '))

    if text == None:
        text = (soup.find('div', style = "TEXT-ALIGN: justify; MARGIN: 0cm 0cm 8pt").get_text())
        
        print(text)
    else :
        
        print(text.text)
    



    



    if n_line >= (len(link)-1):
        return
    
    n_line += 1

    html_to_csv(n_line)

html_to_csv(n_line)