import json
with open("pods.json", "r") as file:
    data = json.load(file)

for item in data["items"]:
    print(f"{item["metadata"]["name"]}: {item["status"]["phase"]}")
