import requests
from datetime import datetime, timedelta

def get_live_forecast(city="London"):
    # Step 1: Geocoding - get latitude and longitude for the city
    geocode_url = "https://geocoding-api.open-meteo.com/v1/search"
    try:
        geo_resp = requests.get(geocode_url, params={"name": city, "count": 1, "language": "en", "format": "json"})
        geo_resp.raise_for_status()
        geo_data = geo_resp.json()
        
        if "results" not in geo_data or len(geo_data["results"]) == 0:
            return {"status": "error", "message": f"City '{city}' not found."}
            
        location = geo_data["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        resolved_city_name = location["name"] + ", " + location.get("country", "")
        
    except Exception as e:
        return {"status": "error", "message": "Failed to resolve city coordinates: " + str(e)}

    # Step 2: Fetch weather data
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": lat,
        "longitude": lon,
        "past_days": 3,
        "forecast_days": 4, # 1 current + 3 future
        "hourly": ["temperature_2m", "relative_humidity_2m", "wind_speed_10m", "surface_pressure"],
        "timezone": "auto"
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        
        hourly = data["hourly"]
        times = hourly["time"]
        temps = hourly["temperature_2m"]
        humidities = hourly["relative_humidity_2m"]
        winds = hourly["wind_speed_10m"]
        
        # Get current time string for the timezone, simplified approach:
        # Just use the time index based on actual current UTC time converted to their timezone
        # But an easier hack is to find the closest time in the array to "now"
        now = datetime.now()
        current_hour_str = now.strftime("%Y-%m-%dT%H:00")
        
        history_data = []
        forecast_data = []
        
        is_future = False
        for i in range(len(times)):
            t = times[i]
            # Replace T with space for nicer display
            display_time = t.replace("T", " ") + ":00"
            
            entry = {
                "time": display_time,
                "temperature": temps[i],
                "humidity": humidities[i],
                "wind_speed": winds[i]
            }
            
            # Simplified transition: any time string greater than current hour is future
            if t >= current_hour_str and not is_future:
                is_future = True
                
            if not is_future:
                history_data.append(entry)
            else:
                forecast_data.append(entry)
                
        return {
            "status": "success",
            "city": resolved_city_name,
            "history": history_data,
            "forecast": forecast_data
        }
        
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
