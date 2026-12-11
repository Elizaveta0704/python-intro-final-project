# WorldScope

WorldScope is a Python command-line application that allows users to explore country information. 
Users can search for countries, filter them by region, compare two countries, and view country currencies.

## API

This project uses the [REST Countries API v5](https://api.restcountries.com/countries/v5?response_fields=names.common,capitals,region,population,currencies&limit=100) API.
The API provides country information, including:
- Country name
- Capital city
- Region
- Population
- Currency


## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Elizaveta0704/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```
When the program starts, it fetches country data from the REST Countries API and displays the WorldScope menu.
Users can choose one of five options:
- Search by name
- Filter by region
- Compare 2 countries
- Countries and currencies
- Quit
Enter the corresponding number to select an option. 
The program displays the requested information and returns to the main menu until the user chooses to quit.

## CLI Interactions

- **Search by name** — enter a full or partial country name to find matching countries and display their information, including population, region, capital, and currency.
- **Filter by region** — enter a region name to display all countries matching that region.
- **Compare 2 countries** — enter the names of two countries to display their region, population, and currency side by side.
- **Countries and currencies** — display a list of available countries and their currencies.
- **Quit** — exit the application.

## Data Cleaning Decisions
The data cleaning function removes records with missing or empty country names and strips extra whitespace from country names. 
Population values are converted to integers, and records with invalid or missing population values are skipped. 
Missing region, capital, and currency values are replaced with default values such as "Unknown" and "N/A". 
The cleaned dataset includes five fields: name, population, region, capital, and currency.
## Video Demo

Watch the video demonstration of WorldScope: [WorldScope Video Demo](https://www.loom.com/share/90c40a148da94cf7ab8de81018e279ba)