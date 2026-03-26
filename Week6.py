import urllib.request
from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = ('https://py4e-data.dr-chuck.net/known_by_Anndra.html')
# https://py4e-data.dr-chuck.net/known_by_Anndra.html Link at 18 7 times
html = urllib.request.urlopen(url).read()
soup = BeautifulSoup(html, "html.parser")

lst = list()

tags = soup('a')
for tag in tags:
    lst.append(tag.get('href', None))

toe = (lst[17])

for i in range(6):
    url = toe
    html = urllib.request.urlopen(url).read()
    soup = BeautifulSoup(html, "html.parser")

    lot = list()

    tags = soup('a')
    for tag in tags:
        lot.append(tag.get('href', None))

    toe = (lot[17])

print(toe)



