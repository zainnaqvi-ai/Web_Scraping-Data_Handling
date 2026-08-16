import json

with open('data.json') as file:
    items = json.load(file)

print("Items loaded from JSON:")
for item in items:
    print("-", item)