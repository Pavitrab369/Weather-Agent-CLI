# Weather Agent (CLI)

A small command-line assistant that answers weather questions using Groq and OpenWeatherMap.

## Requirements

- Python 3.10+
- API keys for Groq and OpenWeatherMap

## Setup

1. Install packages:

```sh
pip install -r requirements.txt
# or
pip install pydantic pydantic_ai requests anyio python-dotenv
```

2. Create a `.env` file (you can copy from `sample.env`) and set:

```
GROQ_API_KEY=your_groq_key
WEATHER_API_KEY=your_openweathermap_key
WEATHER_API_URL=http://api.openweathermap.org/data/2.5/weather
```

## Run

```sh
python weather_agent.py
```

Ask for a city’s weather (or type `exit` to quit).

## What it does

- Uses `pydantic_ai.Agent` with `groq:llama-3.1-8b-instant`.
- The `get_weather_forecast` tool calls OpenWeatherMap in metric units and returns a `WeatherForecast` model.
