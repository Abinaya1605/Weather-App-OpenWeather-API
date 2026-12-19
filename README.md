Weather App with Live OpenWeather API

Project Description

This is a Python-based Weather Application that fetches real-time weather information for different cities using the OpenWeather API.

Features

- Get live weather information by city name.
- Display temperature in Celsius.
- Display humidity percentage.
- Show weather description.
- Display wind speed.
- Handle invalid city names.
- Handle API and network errors.
- Simple command-line interface.

Technologies Used

- Python
- Requests Library
- OpenWeather API
- JSON

Requirements

- Python 3
- Requests library
- OpenWeather API key

How to Run

1. Install Python.
2. Install the requests library using:
   "pip install requests"
3. Create an OpenWeather API key.
4. Configure your API key securely in a ".env" file.
5. Run the program using:
   "python main.py"

API Key Security

The API key is stored separately and should never be uploaded to GitHub. The ".env" file is excluded using ".gitignore".

Sample Output

WELCOME TO WEATHER APP

Enter city name: Chennai

====== WEATHER REPORT ======
City: Chennai
Temperature: Live temperature °C
Humidity: Live humidity %
Weather: Weather description
Wind Speed: Live wind speed m/s
============================

Project Status

Basic weather information retrieval is implemented. Additional forecast functionality can be added.

Developed Using

Python Programming – InternCircle Project 05
