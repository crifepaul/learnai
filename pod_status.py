pods = {
    "web-1": "Running",
    "web-2": "Running",
    "api-1": "CrashLoopBackOff",
    "db-1": "Pending",
    "worker-1": "Running",
}

count={}
for status in pods.values():
    count[status]=count.get(status,0) + 1

for name,total in count.items():
    print(f"{name} {total}")

for pod,status in pods.items():
    if status != 'Running':
        print(f"{pod} is not running")
