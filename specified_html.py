from bs4 import BeautifulSoup
from selenium import webdriver
import time
import requests
import csv
import re

n_line = 0
driver = webdriver.Chrome()

with open('url_teste.txt','r') as file:
    lines=file.readlines()

len_file = len(lines)


def  div_find_add_csv(n_line):
    driver = webdriver.Chrome()
    if n_line>=len_file:
        return
    else:
        url = driver.get(lines[n_line])
    time.sleep(2)
    html_content = driver.page_source
    
    soup = BeautifulSoup(html_content, 'html.parser')    
    time.sleep(1)

    div_valores = soup.find_all("div" , style="float:left;width:155px;height:25px;line-height:25px;text-align:right;")
    n=0
    for div in div_valores:
        b_element = div.find("b")
        if n==0:
            valor_base=b_element
            print(valor_base)
        elif n==1:
            valor_abertura=b_element
            print(valor_abertura)
        elif n==2:
            lance_atual=b_element
            print(lance_atual)
        elif n==3:
            inicio_leilao = b_element
            print(inicio_leilao)
        elif n == 4:
            fim_leilao = b_element
            print(inicio_leilao)        
        n+=1
 
    tipo_div = soup.find("div" , style  ="float:left;width:305px;height:20px;line-height:20px;padding:10px;background-color:#444444;font-size:16px;color:#FFFFFF;")
    tipo= tipo_div.find("b") 
    print(tipo)

    subtipo_div = soup.find("div" , style="float:left;width:310px;height:20px;line-height:20px;padding:10px;background-color:#444444;font-size:16px;color:#FFFFFF;")
    subtipo = subtipo_div.find("b")
    print(subtipo)

    tipologia_div = soup.find_all("div",style="float:left;width:120px;height:20px;line-height:20px;font-size:14px;")
    tipologia = tipologia_div[1].get_text(strip=True)
    print(tipologia)


    area_priv_div = soup.find_all("div",style="float:left;width:160px;height:20px;line-height:20px;font-size:14px;")
    area_priv = area_priv_div[1].get_text(strip=True)
    print(area_priv)

    area_dep_div = soup.find_all("div", style="float:left;width:165px;height:20px;line-height:20px;font-size:14px;")
    area_dep = area_dep_div[1].get_text(strip=True)
    print(area_dep)

    area_total_div = soup.find_all("div",style="float:left;width:120px;height:20px;line-height:20px;font-size:14px;")
    area_total = area_total_div[3].get_text(strip=True)
    print(area_total)

    codigo_postal_div = soup.find_all("div",style="float:left;width:640px;min-height:20px;line-height:20px;")
    codigo_postal = codigo_postal_div[16].get_text(strip=True)
    print(codigo_postal)

    localizacao_div = soup.find_all("div",style="float:left;width:640px;min-height:20px;line-height:20px;")
    localizacao = localizacao_div[17].get_text(strip=True)
    

    matches = re.findall(r'Distrito:\s*(.*?)\s*Concelho:\s*(.*?)\s*Freguesia:\s*(.*)', localizacao)

    if matches:
        result = [match.strip() for match in matches[0]]
        print(result)

        distrito = result[0]
        concelho = result[1]
        freguesia = result[2]

    link = url

    n_line +=1
    div_find_add_csv(n_line)

div_find_add_csv(n_line)


#codigo_postal nao funcionapara todo o tipo de html