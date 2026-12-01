import requests

response = requests.get("https://api.agify.io/?name=michael")
data = response.json()

print(f"Status code: {response.status_code}")
print(f"Response: {data}")
