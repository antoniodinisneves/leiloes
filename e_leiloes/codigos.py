from selenium import webdriver
from bs4 import BeautifulSoup
import time

# Set the path to your WebDriver executable

# Create a new instance of the Chrome driver
driver = webdriver.Chrome()

# Navigate to the webpage
driver.get('https://www.e-leiloes.pt/listagem.aspx')

# Scroll to the bottom of the page
last_height = driver.execute_script("return document.documentElement.scrollHeight")

while True:
    # Scroll down to the bottom
    driver.execute_script("window.scrollTo(0, document.documentElement.scrollHeight);")

    # Wait for the page to load
    time.sleep(4)

    # Calculate the new height of the page
    new_height = driver.execute_script("return document.documentElement.scrollHeight")

    # Check if the page height has remained the same
    if new_height == last_height:
        break

    last_height = new_height

# Get the fully rendered HTML content
html_content = driver.page_source

# Close the browser
driver.quit()

# Parse the HTML content with Beautiful Soup
soup = BeautifulSoup(html_content, 'html.parser')

# Find the div elements with a specific class
divs = soup.find_all('div', class_='PaginacaoBemArea')

# Process the filtered div elements
with open ('url.txt','w') as file:
    file.truncate(0)

    for div in divs:
        # Find the <a> tag within the div
        a_tag = div.find('a')

        # Check if the <a> tag is found
        if a_tag is not None:
            # Get the value of the href attribute
            href = a_tag['href']

            # Print the href value
            file.write(href+'\n')
        else:
            print("<a> tag not found within the div.")
    

