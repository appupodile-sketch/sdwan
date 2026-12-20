

data = {
    "hostname": "Router1",
    "interfaces": [
        {"name": "Gig0/0", "ip_address": "192.168.1.1"},
        {"name": "Gig0/1", "ip_address": "10.10.10.1"}
    ]
}

for interface in data["interfaces"]:
    ip = interface["ip_address"]
    print(ip)



"""
#pip install requests
import requests
import json

# API URL
url = "https://jsonplaceholder.typicode.com/users"

# Make API GET request
response = requests.get(url)

# Check response status
if response.status_code == 200:

    # Retrieve JSON response
    data = response.json()

    # Print JSON data
    print(json.dumps(data, indent=4))

else:
    print("API request failed:", response.status_code)
"""