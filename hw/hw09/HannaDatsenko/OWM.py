from pyowm import OWM


def get_weather(city):
    
    API_KEY = 'ef2206ff5da67de63306d0b143e20872'
    # ---------- FREE API KEY examples ---------------------

    owm = OWM(API_KEY)
    mgr = owm.weather_manager()


    # Search for current weather in London (Great Britain) and get details
    observation = mgr.weather_at_place(city)
    w = observation.weather

    weather_info = "Status: " + w.detailed_status + "\n" + "Wind: " + str(w.wind()) + "\n" + "Humidity: " + str(w.humidity) + "\n" + "Temperature: " + str(w.temperature('celsius')) + "\n" + "Rain: " + str(w.rain) + "\n" + "Heat Index: " + str(w.heat_index) + "\n" + "Clouds: " + str(w.clouds)

    return weather_info

    

