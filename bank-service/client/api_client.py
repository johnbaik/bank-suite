import os

import requests

# Where the API runs; override with the API_BASE_URL environment variable
BASE_URL = os.environ.get("API_BASE_URL", "http://localhost:5000/api/v1")


# Prints one line per request: method, URL, status code and response body
def show(response: requests.Response) -> None:
    print(f"{response.request.method:6} {response.url} -> {response.status_code} {response.text.strip()}")


# List all banks
show(requests.get(f"{BASE_URL}/banks"))

# Create a bank; the response holds the new id
new_bank = {
    "name": "Alpha Bank",
    "location": "Athens",
}
response = requests.post(f"{BASE_URL}/banks", json=new_bank)
show(response)
bank_url = f"{BASE_URL}/banks/{response.json()['id']}"

# Read the new bank
show(requests.get(bank_url))

# Update it
updated_bank = {
    "name": "Alpha Bank",
    "location": "Patras",
}
show(requests.put(bank_url, json=updated_bank))

# Delete it
show(requests.delete(bank_url))

# Read it again: 404, it no longer exists
show(requests.get(bank_url))
