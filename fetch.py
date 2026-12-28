from datetime import datetime
from zoneinfo import ZoneInfo
import requests

url = "https://api.open-meteo.com/v1/forecast"
PARAMS = {
	"latitude": 35.66,
	"longitude": 139.73,
	"hourly": ["temperature_2m", "precipitation_probability"],
	"timezone": "Asia/Tokyo",
}

def get_forecast():
	
	response = requests.get(url, params=PARAMS, timeout=10)
	response.raise_for_status()

	hourly = response.json()["hourly"]
	now = datetime.now(ZoneInfo("Asia/Tokyo")).hour
	window = slice(now, now + 2 * 5, 2)

	temps = [round(t) for t in hourly["temperature_2m"][window]]
	rain = hourly["precipitation_probability"][window]
	return temps, rain


if __name__ == "__main__":
	temps, rain = get_forecast()
	print("Temp:", temps)
	print("Rain:", rain)




