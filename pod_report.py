import json
import sys



def load_pods(filename):
    try:
        with open(filename, "r") as file:
            data = json.load(file)
            return data
    except FileNotFoundError: 
        sys.exit(f"{filename} does not exist")
    except json.JSONDecodeError as err: 
        sys.exit(f"{filename} is not a valid json file: {err}")

def find_unhealthy(pods):
    unhealthy = []
    for pod in pods["items"]:
        phase = pod["status"]["phase"]
        name = pod["metadata"]["name"]
        if phase == 'Succeeded':
            continue
        reason = None
        if phase != 'Running':
            reason = phase
        for container in pod["status"].get("containerStatuses",[]):
            if 'waiting' in container["state"]:
                reason = container["state"]["waiting"]["reason"]
        if reason:
            unhealthy.append((name,reason))


    return unhealthy

def print_report(unhealthy):
    for name,reason in unhealthy:
        print(f"{name}: {reason}")


pods = load_pods("pods.json")
unhealthy = find_unhealthy(pods)
print_report(unhealthy)
