# Country Explorer CLI

## Project Description

Country Explorer is a Python command-line application that allows users to search for countries and explore information about them using the REST Countries API.

The program displays country names, capitals, regions, and populations.

## API Used

REST Countries API: https://restcountries.com/

## Installation

1. Install Python 3.
2. Create and activate a virtual environment.
3. Install the required libraries:

```bash
pip install -r requirements.txt
```

4. Create a free REST Countries API key and set it as an environment variable:

```bash
export RESTCOUNTRIES_API_KEY="your_api_key"
```

## How to Run

From the `week-10` folder, run:

```bash
python main.py
```

## Features

- Search for countries by name, including partial matches.
- Filter countries by region.
- Display capitals, regions, and populations.
- Sort countries by population when filtering by region.
- Handle invalid menu choices and unsuccessful API requests.
- Display `N/A` when a capital is unavailable.

## How It Works

The application fetches data from the REST Countries API, converts the JSON response into a list of Python dictionaries, and lets users explore the data through an interactive menu.

The user can enter `1` to search by country name, `2` to filter by region, or `3` to exit.