# Country Explorer

## About the Project

For my final project, I decided to create a Country Explorer using Python and the REST Countries API.

The idea is to make a simple program where users can search for countries and learn basic information about them, like their capital, region, and population.

I wanted to make it interactive instead of just printing a long list of countries.

## API Used

I used the REST Countries API to get country information.

Website: https://restcountries.com/

The program uses the `requests` library to fetch data and converts the JSON response into Python dictionaries.

## How to Install and Run

First, make sure Python 3 is installed.

Install the required packages:

```bash
python -m pip install -r requirements.txt
```

You also need a REST Countries API key. Set it in your terminal:

```bash
export RESTCOUNTRIES_API_KEY="your_api_key"
```

Then run the program:

```bash
python main.py
```

## Features

The program has three menu options:

1. **Search by name:** Enter a country name or part of it to find matching countries.
2. **Filter by region:** Enter a region, such as Asia or Europe, to see countries in that region sorted by population.
3. **Quit:** Exit the program.

The program also handles invalid menu choices, API connection errors, and missing country information.

## What I Learned

While working on this project, I practiced using APIs, working with JSON data, creating functions, and handling errors.

One thing I found useful was separating the code into different functions. It made the program easier to understand and helped me see what each part was responsible for.