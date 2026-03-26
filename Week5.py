from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter - ')
# https://py4e-data.dr-chuck.net/comments_2359848.html
html = urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, "html.parser")

comment_spans = soup.find_all("span", class_="comments")
numbers = [int(span.get_text(strip=True)) for span in comment_spans]
print(sum(numbers))