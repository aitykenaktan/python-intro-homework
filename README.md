# Country Explorer

## Project Description

Country Explorer is a Python command-line application
that allows users to explore country information using
the REST Countries API.

## API Used

REST Countries API v5.

The application retrieves country names, capitals,
regions, and population data.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Set your API key:

```bash
export RESTCOUNTRIES_API_KEY="your_api_key"
```

Run the application:

```bash
python3 main.py
```

## Features

1. Search for countries by name.
2. Filter countries by region.
3. Create a population chart.
4. Exit the application.

The program also handles API connection errors,
missing information, and invalid menu choices.

## Final Project Part II

Option A — Data Visualization.

This extension uses matplotlib to visualize population
data retrieved from the REST Countries API.

## Visualization

The chart answers the following question:

Which ten countries have the largest populations?

The program sorts countries by population and displays
the ten most populated countries in a bar chart.

The main takeaway is that India and China have
significantly larger populations than the other
countries displayed in the chart.

I chose a bar chart because it makes comparing
population sizes easy and clear.

Population values are displayed in millions.

The chart is saved as `population_chart.png`.

![Population Chart](population_chart.png)

## Technologies Used

- Python
- Requests
- Matplotlib
- REST Countries API
- OS module
- Git and GitHub

## Video Demo

Video demonstration is not available at this time.

## Author

Aktan Kassen