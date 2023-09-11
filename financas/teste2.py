from selenium import webdriver
from bs4 import BeautifulSoup
import time
import csv
import re


href_list = []
link = []
new_list = []
num_page = 1
n_line = 0
run = True

driver = webdriver.Chrome()


def get_links (num_page,href_list,link):

    driver.get('https://vendas.portaldasfinancas.gov.pt/bens/consultaVendasCurso.action?freguesia=&concelho=&distrito=&dataMin=&maximo=&tipoConsulta=02&dataMax=&minimo=&modalidade=&tipoBem=&page=')
    print(num_page)


    html_content = driver.page_source

    # Close the browser
    driver.quit()

    # Parse the HTML content with Beautiful Soup
    soup = BeautifulSoup(html_content, 'html.parser')


    td_tags = (soup.find('td', class_= "info-table-title nowrap w100").get_text())
    linhas = int(td_tags.split()[-1])
    return linhas

get_links(num_page,href_list,link)


while run:
    driver.get('https://vendas.portaldasfinancas.gov.pt/bens/consultaVendasCurso.action?freguesia=&concelho=&distrito=&dataMin=&maximo=&tipoConsulta=02&dataMax=&minimo=&modalidade=&tipoBem=&page='+str(num_page))
    print(num_page)


    html_content = driver.page_source

    # Close the browser
    driver.quit()

    # Parse the HTML content with Beautiful Soup
    soup = BeautifulSoup(html_content, 'html.parser')


    a_tags = soup.find_all('a')

    print("test 1")

    for a_tag in a_tags:
        href_value = a_tag.get('href')


        if href_value.startswith('detalheVenda'):
            href = ('https://vendas.portaldasfinancas.gov.pt/bens/'+href_value)
            href_list.append(href)
            print(href_value)
    
    for item in href_list: 
        if item not in link:
            link.append(item)  # Write each item to the file
    

    if len(link) >= linhas:
        run == False




with open("url_finan.txt", "w") as file:
    for line in link:
        file.write(line + "\n")