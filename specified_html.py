from bs4 import BeautifulSoup
from selenium import webdriver
import time
import requests
import csv
import re



driver = webdriver.Chrome()
file_path = "scrapped_html.csv"


        



with open('url_teste.txt','r') as file:
    lines=file.readlines()

len_file = len(lines)
n_line = 0


with open(file_path, "a", newline="") as f:
    f.truncate(0)
    writer = csv.writer(f)
    writer.writerow(["valor base", "valor abertura","lance atual","inicio do leilão","fim do leilão","tipo","subtipo","tipologia","área privativa","área dependente","área total","distrito","conselho","freguesia","link"])


while n_line<len_file:
    

    driver.get(lines[n_line])
    time.sleep(1)
    html_content = driver.page_source
    
    soup = BeautifulSoup(html_content, 'html.parser')    
    time.sleep(1)

    div_valores = soup.find_all("div" , style="float:left;width:155px;height:25px;line-height:25px;text-align:right;")
    n=0
    for div in div_valores:
        b_element = div.find("b")
        if n==0:
            valor_base = (b_element.text).replace(' ', '').replace('\xa0', '').replace('€','')
        elif n==1:
            valor_abertura = (b_element.text).replace(' ','').replace('\xa0','').replace('€','')
        elif n==3:
            inicio_leilao = ((b_element.text).strip()[0:10]).replace('/','-')
        elif n == 4:
            fim_leilao = b_element.text[0:10].replace('/', '-')
        n+=1


    lance_div = soup.find('div',style="float:left;width:255px;height:20px;line-height:20px;padding:10px;background-color:#3c5998;color:#FFFFFF;font-size:16px;")
    lance_atual = lance_div.get_text().replace('\xa0', ' ')[12:24].replace(' ', '').replace('€', '')




    tipo_div = soup.find("div" , style  ="float:left;width:305px;height:20px;line-height:20px;padding:10px;background-color:#444444;font-size:16px;color:#FFFFFF;")
    tipo= tipo_div.find("b").text

    subtipo_div = soup.find("div" , style="float:left;width:310px;height:20px;line-height:20px;padding:10px;background-color:#444444;font-size:16px;color:#FFFFFF;")
    subtipo = subtipo_div.find("b").text

    tipologia_div = soup.find_all("div",style="float:left;width:120px;height:20px;line-height:20px;font-size:14px;")
    tipologia = tipologia_div[1].get_text(strip=True)


    area_priv_div = soup.find_all("div",style="float:left;width:160px;height:20px;line-height:20px;font-size:14px;")
    area_priv = area_priv_div[1].get_text(strip=True)

    area_dep_div = soup.find_all("div", style="float:left;width:165px;height:20px;line-height:20px;font-size:14px;")
    area_dep = area_dep_div[1].get_text(strip=True)

    area_total_div = soup.find_all("div",style="float:left;width:120px;height:20px;line-height:20px;font-size:14px;")
    area_total = area_total_div[3].get_text(strip=True)
       

    localizacao_div = soup.find_all("div",style="float:left;width:640px;min-height:20px;line-height:20px;")
    

    for div in localizacao_div:
        string = div.get_text()
        if string.startswith("Distrito:") or string.startswith("Distrito:"):
            distrito = re.search(r"Distrito:\s*(.*?)\s+Concelho:", string).group(1).strip()
            concelho = re.search(r"Concelho:\s*(.*?)\s+Freguesia:", string).group(1).strip()
            freguesia = re.search(r"Freguesia:\s*(.*?)$", string).group(1).strip()
    

    link = lines[n_line]


    
    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([valor_base,valor_abertura,lance_atual,inicio_leilao,fim_leilao,tipo,subtipo,tipologia,area_priv,area_dep,area_total,distrito,concelho,freguesia,link,"\n"])
        f.close
    
            
                

    n_line +=1
    

file.close()
