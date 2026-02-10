import requests 
from bs4 import BeautifulSoup 

url= "https://it-akademija.com/" 
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
title = soup.find("h1")
print(title.get_text())
