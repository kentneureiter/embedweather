import time
import atexit
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from RPLCD.gpio import CharLCD
from RPi import GPIO

from fetch import get_forecast
from display import show


def main():
	lcd = CharLCD(numbering_mode=GPIO.BCM, cols=16, rows=2,
		pin_rs=25, pin_e=24, pins_data=[23, 17, 18, 22])
	atexit.register(lcd.close, clear=True)
	lcd.clear()
	lcd.write_string("Loading...")
	last_hour = None

	while True:
		hour = datetime.now(ZoneInfo("Asia/Tokyo")).hour
		if hour != last_hour:
			try:
				temps, rain = get_forecast()
				show(lcd, temps, rain)
				mark = " "
				last_hour = hour
				print("Updated:", temps, rain, flush=True)
			except requests.RequestException as error:
				mark = "!"
				print("Update failed:", error, flush=True)
			lcd.cursor_pos = (0, 15)
			lcd.write_string(mark)
		time.sleep(60)


if __name__ == "__main__":
	main()
