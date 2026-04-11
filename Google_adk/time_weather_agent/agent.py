import requests
import datetime
import pytz
from google.adk.agents import Agent
 
# Replace with your actual API key from OpenWeatherMap
API_KEY = "983fe39008d9f487f74d9f0e8715c717"
 
def get_weather_and_time(city: str) -> dict:
    """
    Fetches real-time weather and local time for any city worldwide.
    """
    # 1. Fetch Weather Data
    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(weather_url).json()
 
    if response.get("cod") != 200:
        return {
            "status": "error",
            "error_message": f"Could not find data for '{city}'. Please check the spelling."
        }
 
    # 2. Extract Weather Details
    temp = response["main"]["temp"]
    desc = response["weather"][0]["description"]

    # 3. Calculate Local Time using Timezone Offset (seconds from UTC)
    timezone_offset = response["timezone"]
    utc_now = datetime.datetime.now(datetime.timezone.utc)
    local_time = utc_now + datetime.timedelta(seconds=timezone_offset)

    report = (
        f"In {city.title()}, it is currently {local_time.strftime('%I:%M %p')}. "
        f"The weather is {desc} with a temperature of {temp}°C."
    )
 
    return {
        "status": "success",
        "report": report
    }
 
# Initialize your Agent with the dynamic tool
root_agent = Agent(
    name="global_weather_agent",
    model="gemini-2.5-flash",
    description="An agent that provides real-time time and weather for any city.",
    instruction="Use the get_weather_and_time tool to help users with global data.",
    tools=[get_weather_and_time],
)