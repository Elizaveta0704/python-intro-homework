import os
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()
headers = {
    "Authorization": f"Bearer {API_KEY}"
}

url = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population"

try:
    response = requests.get(url,headers=headers) 
    response.raise_for_status()
    data = response.json()
    countries = data["data"]["objects"]
    print(len(countries))

except requests.exceptions.RequestException as e:
    print(f"API request failed: {e}")
    exit()

cleaned_countries = []

for country in countries:
    cleaned_countries.append({
        "name": country["names"]["common"],
        "capital": country["capitals"][0]['name'] if country.get("capitals") else "N/A",
        "region": country["region"],
        "population": country["population"]
    })

def search_by_name():
    name = input('Enter name ').lower()
    for country in cleaned_countries:
        if name in country['name'].lower():
            print(f"Country: {country['name']}, Capital: {country['capital']}, Region: {country['region']}, Population: {country['population']:,}")   

def get_population(country):
    return country['population']

def filter_by_region():
    region = input('Enter region name: ').lower()
    filtered_countries = []
    for country in cleaned_countries:
        if region == country['region'].lower():
            filtered_countries.append(country)   
    sorted_countries = sorted(filtered_countries, key=get_population, reverse=True)
    for country in sorted_countries:
        print(f"Country: {country['name']}, Capital: {country['capital']}, Region: {country['region']}, Population: {country['population']:,}")

def main_menu():
    while True:
        print('=== Country Explorer ===')
        print('1. Search by name')
        print('2. Filter by region')
        print('3. Quit')
    
        option = input('Choose an option (1-3):')
        if option == "1":
            search_by_name()
        elif option == "2":
            filter_by_region()
        elif option == "3":
            print('Goodbye!')
            break    
        else:
            print('Wrong input')        
main_menu()