import urllib.request,urllib.parse,urllib.error
from bs4 import BeautifulSoup
import ssl

url = input("Enter :")
html = urllib.request.urlopen(url).read()
soup = BeautifulSoup(html,"html.parser")
print(soup.title)
print(soup.get_text()[:3000])

oems = ["Ather","Bajaj","TVS","Ola"]
for oem in oems:
    model_name = soup.find("h2")
    oem = soup.find(oem)
    price = soup.find("span",class_ = "price")

print(model_name)
print(oem)
print(price)
