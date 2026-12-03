import requests
import os

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found.")
    exit()

headers = {"Authorization": f"Bearer {API_KEY}"}

url = "https://api.restcountries.com/countries/v5"

countries = []
offset = 0

try:
    while True:
        params = {
            "response_fields": "names.common,capitals,region,population",
            "limit": 100,
            "offset": offset
        }

        print(f"Fetching countries from offset {offset}...")
        response = requests.get(url, headers=headers, params=params, timeout=20)
        print(f"Status code: {response.status_code}")
        if response.status_code != 200:
            print(f"Error: Request failed with status code {response.status_code}")
            exit()

        data = response.json()

        for country in data["data"]["objects"]:
            countries.append(country)

        if not data["data"]["meta"]["more"]:
            break

        offset += 100

except requests.exceptions.RequestException as e:
    print(f"Error fetching data: {e}")
    exit()

print(f"Found {len(countries)} countries")

cleaned = []

for country in countries:
    capital_list = country.get("capitals")

    cleaned.append({
        "name": country["names"]["common"],
        "capital": capital_list[0]["name"] if capital_list else "N/A",
        "region": country["region"],
        "population": country["population"]
    })

while True:
    print("\n=== Country Explorer ===")
    print("1. Search by name")
    print("2. Filter by region")
    print("3. Quit")

    choice = input("Choose an option (1-3): ")

    if choice == "1":
        search = input("Search: ").lower()

        for country in cleaned:
            if search in country["name"].lower():
                print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")

    elif choice == "2":
        region = input("Enter region: ").lower()
        matches = []

        for country in cleaned:
            if country["region"].lower() == region:
                matches.append(country)

        matches = sorted(matches, key=lambda c: c["population"], reverse=True)

        for country in matches:
            print(f"{country['name']} - Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option. Try again.")