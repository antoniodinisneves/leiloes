from bs4 import BeautifulSoup
from selenium import webdriver
import requests
import csv

n_line = 0
driver = webdriver.Chrome()

with open('url_teste.txt','r') as file:
    lines=file.readlines()

f = open("scrapped.csv", "w")
writer = csv.writer(f)

def  div_find_add_csv(n_line):
    driver = webdriver.Chrome()
    driver.get(lines[n_line])

    html_content = driver.page_source

    soup = BeautifulSoup(html_content, 'html.parser')    

    # Find all the <b> elements
    b_elements = soup.find_all('b')

    # Print the contents of the <b> elements
    for b in b_elements:
        print(b.text)
 
    

    n_line += 1 


div_find_add_csv(n_line)


        
