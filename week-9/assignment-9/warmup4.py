import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")
    if response.status_code == 200:
        data = response.json()

        print(f"Status code: {response.status_code}")
        print(f"Response: {data}")
except requests.exceptions.RequestException as e:
        print(f"Error: could not reach the server. Check your connection and try again.")
else:
     print("Error: Request failed with status code 429")