import requests
from bs4 import BeautifulSoup

url = "https://it-akademija.com/" 
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
courses = soup.find_all("h3") 
for course in courses:
    print(course.get_text())
    

