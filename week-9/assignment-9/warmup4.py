import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")

    if response.status_code == 200:
        data = response.json()
        print(data)
    else:
        print(f"Error: Request failed with status code {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"Error: Could not reach the server. {e}")