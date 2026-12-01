import requests

response = requests.get("https://api.agify.io/?name=michael")
data = response.json()
print(f"""Name: {data["name"] }
Predicted age: {data["age"]} 
Birthday: {data.get("birthday", "Not available")}""")