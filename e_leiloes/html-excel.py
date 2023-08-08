from bs4 import BeautifulSoup
import requests
import csv

file = open("scrapped.csv", "w")
writer = csv.writer(file)

writer.writerow(["valor base", "valor abertura","lance atual","inicio do leilão","fim do leilão","tipo","subtipo","tipologia","área privativa","área dependente","área total","distrito","conselho","código postal","executado","link"])

file.close()
