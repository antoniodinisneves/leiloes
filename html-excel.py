from bs4 import BeautifulSoup
import requests
import csv

quotes_to_scrape = requests.get("https://quotes.toscrape.com/")
soup = BeautifulSoup(quotes_to_scrape.text, "html.parser")
quotes = soup.findAll("span", attrs={"class":"text"})
authors = soup.findAll("small", attrs={"class":"author"})

file = open("scrapped.csv", "w")
writer = csv.writer(file)

writer.writerow(["QOUTES", "AUTHORS"])

for quote, author in zip(quotes, authors):
    print(quote.text + " - " + author.text)
    writer.writerow([quote.text, author.text])

file.close()
