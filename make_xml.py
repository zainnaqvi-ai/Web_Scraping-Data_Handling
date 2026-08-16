import urllib.request
import ssl
import xml.etree.ElementTree as ET
from bs4 import BeautifulSoup

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = ""
handle = urllib.request.urlopen(url, context=ctx)
soup = BeautifulSoup(handle, "html.parser")

# 1. Create the root tag: <services>
root = ET.Element('services')

# 2. Add each scraped title as a child tag: <service>Title</service>
for tag in soup('h3'):
    text = tag.get_text(strip=True)
    if len(text) > 0:
        child = ET.SubElement(root, 'service')
        child.text = text

# 3. Save to data.xml
tree = ET.ElementTree(root)
tree.write('data.xml', encoding='utf-8', xml_declaration=True)

print("Done! Saved XML to data.xml")