import json
import sys

try:
    with open("pod.json", "r") as file:
        data = json.load(file)

except FileNotFoundError: 
    sys.exit("pod.json does not exist")
except json.JSONDecodeError as err: 
    sys.exit(f"pod.json is not a valid json file: {err}")

for item in data["items"]:
    print(f"{item["metadata"]["name"]}: {item["status"]["phase"]}")
