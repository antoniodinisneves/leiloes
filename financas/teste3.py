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
        print(soup)

    a_tags = soup.find_all('a')

    print("test 1")

    for a_tag in a_tags:
        href_value = a_tag.get('href')


        if href_value.startswith('detalheVenda'):
            href = ('https://vendas.portaldasfinancas.gov.pt/bens/'+href_value)
            href_list.append(href)
            print(href_value)
                

    print("test 2")

    td_tags = (soup.find('td', class_= "info-table-title nowrap w100").get_text())
    linhas = int(td_tags.split()[-1])



    for item in href_list: 
        if item not in link:
            link.append(item)  # Write each item to the file
    
    print("test 3")
    if len(link) >= linhas:
        print(len(link),'>=',linhas)
        print('Fim!!')
        return link
    print("test 4")




    num_page+=1
    print("test 5")



    get_links(num_page,href_list,link)
get_links(num_page,href_list,link)

with open("url_finan.txt", "w") as file:
    for line in link:
        file.write(line + "\n")

    



