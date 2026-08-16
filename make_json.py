import urllib.request
import ssl
import json
from bs4 import BeautifulSoup

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = ""
handle = urllib.request.urlopen(url, context=ctx)
soup = BeautifulSoup(handle, "html.parser")

# 1. Collect heading texts into a list
services = []
for tag in soup('h3'):
    text = tag.get_text(strip=True)
    if len(text) > 0:
        services.append(text)

# 2. Save the list to a JSON file
with open('data.json', 'w') as file:
    json.dump(services, file, indent=4)

print("Done Saved", len(services), "items to data.json")