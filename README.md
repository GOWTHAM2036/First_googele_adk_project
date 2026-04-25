# First Google ADK Project

A collection of AI agents built with [Google Agent Development Kit (ADK)](https://google.github.io/adk-docs/) and powered by Google Gemini models. Each agent demonstrates a different use-case around real-time information retrieval.

---

## Project Structure

```
First_googele_adk_project/
└── Google_adk/
    ├── Weather_Agent/          # Agent that fetches real-time weather for any city
    │   ├── __init__.py
    │   └── agent.py
    ├── time_agent/             # Agent that returns the current time for any timezone
    │   ├── __init__.py
    │   └── agent.py
    └── time_weather_agent/     # Combined agent — weather + local time for any city
        ├── __init__.py
        └── agent.py
```

---

## Agents

### 1. Weather Agent (`Google_adk/Weather_Agent`)

Provides real-time weather conditions for any city worldwide.

- **Tool:** `get_weather(city: str)`
- **Data source:** [OpenWeatherMap API](https://openweathermap.org/api)
- **Model:** `gemini-2.5-flash`
- **Returns:** temperature, feels-like temperature, humidity, and weather condition description.

**Example response:**
```
Weather in London:
- Condition: light rain
- Temperature: 14°C
- Feels Like: 12°C
- Humidity: 82%
```

---

### 2. Time Agent (`Google_adk/time_agent`)

Returns the current date and time for any city or timezone.

- **Tool:** `get_current_time(location: str)`
- **Timezone library:** `pytz`
- **Model:** `gemini-3-flash-preview`
- **Input format:** `Continent/City` (e.g., `America/New_York`, `Asia/Kolkata`)
- **Returns:** current time (12-hour format) and date.

**Example response:**
```json
{
  "status": "success",
  "location": "Asia/Kolkata",
  "time": "09:15 AM",
  "date": "2026-04-25"
}
```

---

### 3. Time & Weather Agent (`Google_adk/time_weather_agent`)

A combined agent that provides both local time and weather for any city in a single response.

- **Tool:** `get_weather_and_time(city: str)`
- **Data source:** OpenWeatherMap API (timezone offset extracted from API response)
- **Model:** `gemini-2.5-flash`
- **Returns:** current local time, weather description, and temperature.

**Example response:**
```
In Mumbai, it is currently 09:15 AM. The weather is few clouds with a temperature of 31°C.
```

---

## Prerequisites

- Python 3.9+
- A [Google AI / Gemini API key](https://aistudio.google.com/app/apikey)
- An [OpenWeatherMap API key](https://home.openweathermap.org/users/sign_up) (free tier is sufficient)

---

## Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/GOWTHAM2036/First_googele_adk_project.git
   cd First_googele_adk_project
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install google-adk requests pytz
   ```

4. **Set your Gemini API key**
   ```bash
   export GOOGLE_API_KEY="your_gemini_api_key"
   ```

---

## Running an Agent

Use the `adk` CLI from inside the `Google_adk` directory:

```bash
cd Google_adk

# Run the weather agent
adk run Weather_Agent

# Run the time agent
adk run time_agent

# Run the combined time + weather agent
adk run time_weather_agent
```

You can also launch the interactive ADK web UI:

```bash
adk web
```

---

## Configuration

The OpenWeatherMap API key is currently hardcoded in `Weather_Agent/agent.py` and `time_weather_agent/agent.py`. For production use, replace it with an environment variable:

```python
import os
API_KEY = os.environ.get("OPENWEATHER_API_KEY")
```

Then set it before running:
```bash
export OPENWEATHER_API_KEY="your_openweathermap_api_key"
```

---

## Tech Stack

| Component | Technology |
|-----------|-----------|
| Agent Framework | [Google ADK](https://google.github.io/adk-docs/) |
| LLM | Google Gemini (`gemini-2.5-flash`, `gemini-3-flash-preview`) |
| Weather Data | OpenWeatherMap REST API |
| Timezone Handling | `pytz` |
| Language | Python 3.9+ |

---

## License

This project is open-source and available under the [MIT License](LICENSE).
