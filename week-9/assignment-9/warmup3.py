import requests

def largest_by_population ():
    url = "https://restcountries.com/v3.1/all"
    params = {"fields": "name,capital,region,population"}

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    print(data.keys())
    print(data)
    print(type(data))

    cleaned = []

    for country in data:        
        cleaned.append({
            "name": country["name"]["common"],
            "capital": country["capital"][0] if country.get("capital") else "N/A",               
            "region": country["region"],
            "population": country["population"]
            })

    largest_population = 0
    largest_country = ""

    for country in cleaned:
        if country ['population'] > largest_population:
            largest_population = country["population"]
            largest_country = country["name"]
    return largest_country
result = largest_by_population()
print(result)       