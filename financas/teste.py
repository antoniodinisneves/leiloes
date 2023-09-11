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












import requests
from bs4 import BeautifulSoup

href_list = []
link = [] 
new_list = []
num_page = 1
n_line = 0


def get_links(num_page,href_list,link):

    # Replace this URL with the one you want to fetch
    url = ('https://vendas.portaldasfinancas.gov.pt/bens/consultaVendasCurso.action?freguesia=&concelho=&distrito=&dataMin=&maximo=&tipoConsulta=02&dataMax=&minimo=&modalidade=&tipoBem=&page='+str(num_page))


    response = requests.get(url)


    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
      

    a_tags = soup.find_all('a')


    for a_tag in a_tags:
        href_value = a_tag.get('href')


        if href_value.startswith('detalheVenda'):
            href = ('https://vendas.portaldasfinancas.gov.pt/bens/'+href_value)
            href_list.append(href)
            
                


    td_tags = (soup.find('td', class_= "info-table-title nowrap w100").get_text())
    linhas = int(td_tags.split()[-1])



    for item in href_list: 
        if item not in link:
            link.append(item)  # Write each item to the file
    
    if len(link) >= linhas:
        print(len(link),'>=',linhas)
        print('Fim!!')
        return link
    
    if num_page == 1:
        print(link)


    num_page+=1

    get_links(num_page,href_list,link)
get_links(num_page,href_list,link)





def html_to_csv (n_line):
    data = []

    response = requests.get(link[n_line])

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')
        
    


    preco_base = (((soup.find('th', class_ = 'top left').text) .split())[11])
    if preco_base == "melhor":
        preco_base = "M_oferta"
    


    fim_leilao = (soup.find_all('span', class_ = 'info-element-text'))
    fim_leilao = (((fim_leilao[-2].text).split())[0])
    
    

    # Convert the input date string to a datetime object
    date_obj = datetime.strptime(fim_leilao,'%Y-%m-%d')

    # Format the datetime object as a string in 'DD/MM/YYYY' format
    fim_leilao = date_obj.strftime('%d/%m/%Y')

    print(fim_leilao)

    text = (soup.find('span', style='FONT-FAMILY: '))

    if text == None:
        try:

            text_div = (soup.find('div', style="TEXT-ALIGN: justify; MARGIN: 0cm 0cm 8pt"))
            text = text_div[0].get_text(strip=True)
        
        except:

            span_element = soup.find ('font', size="2")

            if span_element is not None:
                # Extract all the text from the <span> element and remove leading/trailing whitespace
                text = span_element.get_text(strip=True)
                print(text)
            
    else:
        text = (text.text).lower()

        print(text)
        
        # List of keywords to search for (some keywords in lowercase and some in uppercase)
    keywords = ["apartamento", "moradia", "loja", "terreno de construção", "rústico", "terreno rústico", "escritório", "quinta", "garagem","prédio"]

    
    
    lowercase_keywords = [keyword.lower() for keyword in keywords]

    # Check if any of the lowercase keywords are present in the lowercase text
    if text is not None and lowercase_keywords is not None:
        found_keywords = [keyword for keyword in lowercase_keywords if keyword in text]
    else:
        found_keywords = []

    if found_keywords:
        print("The text contains one or more of the following keywords:")
        for keyword in found_keywords:
            print(keyword)
    else:
        print("None of the keywords are found in the text.")
    
    

    tipologia = re.findall (r'\bt\d\b',str(text),re.IGNORECASE)
    if tipologia:
        print(tipologia)
    else:
        print ('não aplicavel')


    area = re.findall(r'\b(\d+(?:\.\d+)?\s*m²)\b',str(text))
    if area:
        print(area)
    else: 
        print("area not found")


    # Define a list of district names in Portugal, Madeira, and Azores
    districts = [
        "Aveiro", "Beja", "Braga", "Bragança", "Castelo Branco", "Coimbra", "Évora",
    "Faro", "Guarda", "Leiria", "Lisboa", "Madeira", "Portalegre", "Porto", "Santarém",
    "Setúbal", "Viana do Castelo", "Vila Real", "Viseu", "Porto Santo", "Açores",
    "Santa Maria", "São Miguel", "Terceira", "Graciosa", "São Jorge", "Pico", "Faial", "Flores", "Corvo"
    ]



    # Initialize the distrito variable to None
    distrito = None

    # Search for district names in the input string
    for district in districts:
        if re.search(r'\b{}\b'.format(re.escape(district)), str(text), re.I):
            distrito = district
            break

    # Print the found district name (if any)
    if distrito:
        print( distrito)
    else:
        print("No district name found in the input string.")
    
    
    with open('scrapped.csv', "a", newline="") as f:
        writer = csv.writer(f)
        if n_line == 0:
            f.truncate(0)
            writer.writerow(["valor base", "valor abertura","lance atual","inicio do leilão","fim do leilão","subtipo","tipologia","área privativa","área dependente","área total","distrito","conselho","freguesia","link",'modalidade de venda'])
        else:
            writer.writerow([preco_base,"-","-","-",fim_leilao,"Keywords",tipologia,"-","-",area,distrito,"","",link[n_line],"Leilão"])


    if n_line >= (len(link)-1):
        return    
    n_line += 1
    html_to_csv(n_line)
html_to_csv(n_line)