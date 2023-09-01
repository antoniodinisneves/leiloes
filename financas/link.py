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

driver = webdriver.Chrome()

def get_links (num_page,href_list,link):



    # Navigate to the webpage
    driver.get('https://vendas.portaldasfinancas.gov.pt/bens/consultaVendasCurso.action?freguesia=&concelho=&distrito=&dataMin=&maximo=&tipoConsulta=02&dataMax=&minimo=&modalidade=&tipoBem=&page='+str(num_page))
    print(num_page)


    html_content = driver.page_source

    # Close the browser
    driver.quit()

    # Parse the HTML content with Beautiful Soup
    soup = BeautifulSoup(html_content, 'html.parser')


    a_tags = soup.find_all('a')

    for a_tag in a_tags:
        href_value = a_tag.get('href')


        if href_value.startswith('detalheVenda'):
            href = ('https://vendas.portaldasfinancas.gov.pt/bens/'+href_value)
            href_list.append(href)
            print(href_value)



    td_tags = (soup.find('td', class_= "info-table-title nowrap w100").get_text())
    linhas = int(td_tags.split()[-1])



    for item in href_list: 
        
        if item not in link:
            link.append(item)  # Write each item to the file
    
    
    if len(link) >= linhas:
        print(len(link),'>=',linhas)
        print('Fim!!')
        return link
    


    num_page+=1

    get_links(num_page,href_list,link)
get_links(num_page,href_list,link)




with open ('url_finan.txt','w') as file:
    file.truncate(0)
    for item in link :
        file.write(item+'\n')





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
            writer.writerow(["valor base", "valor abertura","lance atual","inicio do leilão","fim do leilão","tipo","subtipo","tipologia","área privativa","área dependente","área total","distrito","conselho","freguesia","link"])
    
    ano_civil = soup.find('th', class_ = 'top left')
    print(ano_civil)

    



    if n_line >= (len(link)-1):
        return
    n_line += 1
    html_to_csv(n_line)
html_to_csv(n_line)