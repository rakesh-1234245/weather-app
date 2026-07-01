import requests

api_key = "e67a05ce436992dc8bbeff79722869dd"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

response = requests.get(url)

data = response.json()

if data["cod"] == 200:

    print("\n======  WEATHER REPORT  ======")
    print("City       :", data["name"])
    print("Temerature :", data["main"]["temp"], "C")
    print("Weather    :", data["weather"][0]["description"].title())
    print("Humidity   :", data["main"]["humidity"], "%")
    print("Wind Speed :", data["wind"]["speed"], "m/s")
    print("================================")

else:
    print("City not found. Please enter a valid city name.")