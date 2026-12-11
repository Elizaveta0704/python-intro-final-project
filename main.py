import os
import csv
import requests

API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

if not API_KEY:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()
    
API_URL = "https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population,currencies&limit=100"
headers = {
    "Authorization": f"Bearer {API_KEY}"
}

def fetch_data():
    try:
        response = requests.get(API_URL, headers=headers, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    
def process_data(data):
    result = []
    for record in data["data"]["objects"]:
        result.append({
            "name": record.get("names", {}).get("common", "Unknown"),
            "population": record.get("population", 0),
            "region": record.get("region", "Unknown"),
            "capital": record.get("capitals", [{}])[0].get("name", "N/A") if record.get("capitals") else "N/A",
            "currency": "Unknown"
        })

        for currency in record.get("currencies", []):
            result[-1]["currency"] = currency.get("name", "Unknown")
            break
    return result

def clean_data(records):
    clean_records = []
    for record in records:
        name = record.get('name')
        if not name:
            continue
        name = name.strip()
        if not name:
            continue    
        region = record.get("region")
        if not region:
            region = "Unknown"

        capital = record.get("capital")
        if not capital:
            capital = "N/A"

        currency = record.get("currency")
        if not currency:
            currency = "Unknown"    

        try:
            population = int(record.get("population"))  
        except (ValueError, TypeError):
            continue 
        clean_records.append({"name": name, "population": population, "region": region, "capital": capital, "currency": currency}) 
    return clean_records  

def export_to_csv(records):
    with open('worldscope.csv', 'w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['name', 'population', 'region', 'capital', 'currency'])
        writer.writeheader()
        writer.writerows(records)      


def display_results(results):
    if not results:
        print("No results found.")
        return
    print(f"\n{len(results)} result(s) found:")
    print("-" * 40)
    for r in results:
        print(r["name"])
        print(f"  Population: {r.get('population', 0):,}")
        print(f"  Region:     {r.get('region', 'Unknown')}")
        print(f"  Capital:     {r.get('capital', 'Unknown')}")
        print(f"  Currency: {r.get('currency', 'Unknown')}")
        print("-" * 40)

def search_country(results):
    name = input('Enter name ').lower().strip()
    if not name:
        print("Please enter a country name.")
        return
    matches = []
    for country in results:
        if name in country['name'].lower():
            matches.append(country)  
    display_results(matches)      

def filter_by_region(result):
    region = input('Enter region name: ').lower().strip()
    if not region:
        print("Please enter a region name.")
        return
    filtered_countries = []
    for country in result:
        if region == country['region'].lower():
            filtered_countries.append(country)   
    display_results(filtered_countries)   

def list_currencies(results):
    if not results:
        print("No countries available.")
        return     
    for country in results:
        print(f"Country: {country['name']}, Currency:  {country['currency']}")

def compare_countries(results):
    country_1 = input("Enter first country: ").lower().strip()
    country_2 = input("Enter second country: ").lower().strip()
    selected_countries = []
    for country in results:
        if country['name'].lower() == country_1 or country['name'].lower() == country_2:
            selected_countries.append(country)
   
    if len(selected_countries) != 2:
        print('One or both countries were not found.')
        return
    first_country = selected_countries[0]
    print(f"\n{first_country['name']}")
    print(f"Region: {first_country['region']}")
    print(f"Population: {first_country['population']:,}")    
    print(f"Currency: {first_country['currency']}")

    second_country = selected_countries[1]
    print(f"\n{second_country['name']}")
    print(f"Region: {second_country['region']}")
    print(f"Population: {second_country['population']:,}")    
    print(f"Currency: {second_country['currency']}")
                
def main():
    data = fetch_data()
    if not data:
        print("No data returned")
        return
    
    records = process_data(data)
    records = clean_data(records)
    export_to_csv(records)

    if not records:
        print("No data returned.")
        return
    
    while True:
        print('Welcome to WorldScope!')
        print('1. Search by name')
        print('2. Filter by region')
        print('3. Compare 2 countries')
        print('4. Countries and currencies')
        print('5. Quit')
        option = input('Choose your option (1-5): ')
        if option == "1":
            search_country(records)
        elif option == "2":
            filter_by_region(records)
        elif option =="3":
            compare_countries(records) 
        elif option == "4":
            list_currencies(records)      
        elif option == "5":
            print('Goodbye!')
            break    
        else:
            print('Wrong input')   
if __name__ == "__main__":
    main()
