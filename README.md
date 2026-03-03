# Weather Dashboard Application

## Project Description

A command-line weather dashboard application built in Python that integrates with the OpenWeatherMap API. The application fetches real-time weather data and displays it in a structured and user-friendly format.

This project demonstrates API integration, external library usage, environment variable management, and modular Python architecture.

---

## Features

- Fetch current weather for any city worldwide
- Display temperature, humidity, wind speed, and conditions
- Secure API key handling using environment variables
- Structured modular project architecture
- Error handling for invalid cities and network issues

---

## Technologies Used

- Python
- requests
- python-dotenv
- OpenWeatherMap API

---

## How to Run

1. Clone the repository
2. Create a `.env` file in the root folder
3. Add your API key:

OPENWEATHER_API_KEY=your_api_key_here

4. Install dependencies:

pip install -r requirements.txt

5. Run the application:

python -m weather_app.main

---

## Project Structure

weather_app/
- config.py
- weather_api.py
- weather_parser.py
- weather_display.py
- main.py

data/
- cache/
- favorites.json

---

## What I Learned

- Working with external APIs
- Making HTTP requests using requests
- Parsing JSON responses
- Using environment variables securely
- Structuring modular Python applications
- Handling network and API errors