import os
import requests
import anyio                      # <-- add
from pydantic import BaseModel
from pydantic_ai import Agent, RunContext
from pydantic_ai.settings import ModelSettings
from dotenv import load_dotenv

load_dotenv()

os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

class WeatherForecast(BaseModel):
    location: str
    temperature: float
    description: str

weather_agent = Agent(
    model="groq:llama-3.1-8b-instant",
    model_settings=ModelSettings(temperature=0.2),
    output_type=str,
    system_prompt="you are a helpful weather assistant. use the 'get_weather_forecast' tool to find current weather conditions for any city. Please provide clean and friendly answers",
)

@weather_agent.tool
def get_weather_forecast(ctx: RunContext, city: str) -> WeatherForecast:
    """
    Returns current weather forecast for a city using OpenWeatherMap API.
    """
    API_URL = os.getenv("WEATHER_API_URL")
    API_KEY = os.getenv("WEATHER_API_KEY")
    params = {
        'q': city,
        'appid': API_KEY,
        'units': 'metric'
    }

    response = requests.get(API_URL, params=params)
    result = response.json()

    return WeatherForecast(
        location=city,
        temperature=result['main']['temp'],
        description=result['weather'][0]['description'].capitalize()
    )

async def main():
    print("Welcome to the Weather Agent!")

    while True:
        question = input("Enter your weather question (or 'exit' to quit): ")
        if question.lower() == 'exit':
            break

        try:
            result = await weather_agent.run(question)
            print(result.output)
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    anyio.run(main)              # <-- use anyio.run to create the async backend