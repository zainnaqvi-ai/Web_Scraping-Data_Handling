import urllib.request
import ssl
from bs4 import BeautifulSoup

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter URL: ')
if len(url) < 1:
    url = ""

handle = urllib.request.urlopen(url, context=ctx)
soap = BeautifulSoup(handle, "html.parser")
text = soap.get_text(strip=True, separator="\n")
print(text)