import time
import atexit
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from RPLCD.gpio import CharLCD
from RPi import GPIO

from fetch import get_forecast
from display import show

def reset_lcd():
	"""Put the LCD in a known state, even if it was already running."""
	GPIO.setmode(GPIO.BCM)
	GPIO.setup([25, 24, 23, 17, 18, 22], GPIO.OUT, initial=GPIO.LOW)
	GPIO.output([23, 17], GPIO.HIGH)    # D4 and D5 on = the number 3
	for _ in range(3):
		GPIO.output(24, GPIO.HIGH)     
		time.sleep(0.001)
		GPIO.output(24, GPIO.LOW)
		time.sleep(0.005)

def main():
	reset_lcd()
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
