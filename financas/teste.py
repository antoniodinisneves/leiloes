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
    else:
        text = text.text
        print(text)
        

    
    

        # List of keywords to search for (some keywords in lowercase and some in uppercase)
    keywords = ["apartamento", "moradia", "loja", "terreno de construção", "rústico", "terreno rústico", "escritório", "quinta", "garagem","prédio"]

    # Convert both the text and keywords to lowercase for case-insensitive matching
    text_lower = text.lower()
    lowercase_keywords = [keyword.lower() for keyword in keywords]

    # Check if any of the lowercase keywords are present in the lowercase text
    found_keywords = [keyword for keyword in lowercase_keywords if keyword in text_lower]

    if found_keywords:
        print("The text contains one or more of the following keywords:")
        for keyword in found_keywords:
            print(keyword)
    else:
        print("None of the keywords are found in the text.")


    tipologia = re.findall (r'\bt\d\b',text, re.IGNORECASE)
    if tipologia:
        print(tipologia)
    else:
        print ('não aplicavel')


    area = re.findall(r'\b(\d+(?:\.\d+)?\s*m²)\b',text)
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
        if re.search(r'\b{}\b'.format(re.escape(district)), text, re.I):
            distrito = district
            break

    # Print the found district name (if any)
    if distrito:
        print( distrito)
    else:
        print("No district name found in the input string.")
    



    if n_line >= (len(link)-1):
        return
    
    n_line += 1

    html_to_csv(n_line)

html_to_csv(n_line)