from bs4 import BeautifulSoup
from selenium import webdriver
import requests
import csv

with open('url_teste.txt','r') as file:
    lines=file.readlines()


for line in lines:
    
    # Create a new instance of the Chrome driver
    driver = webdriver.Chrome()

    html_content = driver.page_source



    # Parse the HTML content with Beautiful Soup
    soup = BeautifulSoup(html_content, 'html.parser')
    divs = soup.find_all('div', class_='PaginacaoBemArea')

    for div in divs:
            # Find the <a> tag within the div
            a_tag = divs.find('a')

            # Check if the <a> tag is found
            if a_tag is not None:
                # Get the value of the href attribute
                href = a_tag['href']

                # Print the href value
                file.write(href+'\n')
            else:
                print("<a> tag not found within the div.")
