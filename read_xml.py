import xml.etree.ElementTree as ET

tree = ET.parse('data.xml')
root = tree.getroot()

print("Items loaded from XML:")
for item in root.findall('service'):
    print("-", item.text)