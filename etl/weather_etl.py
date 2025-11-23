import pandas as pd
from api_client.weather_api import get_weather

def weather_etl(city, api_key, temp_unit="C", wind_unit="m/s", pressure_unit="hPa"):
    """
    Extract → Transform → Load with unit conversions.
    
    temp_unit: "C" or "F"
    wind_unit: "m/s", "km/h", or "mph"
    pressure_unit: "hPa" or "atm"
    """
    data = get_weather(city, api_key)
    
    # Safely get values
    main = data.get("main", {})
    wind = data.get("wind", {})
    
    temp_c = main.get("temp", 0)
    humidity = main.get("humidity", 0)
    pressure_hpa = main.get("pressure", 1013.25)
    wind_speed = wind.get("speed", 0)
    
    # Temperature conversion
    if temp_unit.upper() == "F":
        temp = temp_c * 9/5 + 32
        temp_label = "Temperature (°F)"
    else:
        temp = temp_c
        temp_label = "Temperature (°C)"
    
    # Pressure conversion
    if pressure_unit.lower() == "atm":
        pressure = pressure_hpa / 1013.25
        pressure_label = "Pressure (atm)"
    else:
        pressure = pressure_hpa
        pressure_label = "Pressure (hPa)"
    
    # Wind speed conversion
    if wind_unit.lower() == "km/h":
        wind_speed = wind_speed * 3.6
        wind_label = "Wind Speed (km/h)"
    elif wind_unit.lower() == "mph":
        wind_speed = wind_speed * 2.23694
        wind_label = "Wind Speed (mph)"
    else:
        wind_label = "Wind Speed (m/s)"
    
    df = pd.DataFrame({
        "Parameter": [temp_label, "Humidity (%)", pressure_label, wind_label],
        "Value": [temp, humidity, pressure, wind_speed]
    })
    
    return df
