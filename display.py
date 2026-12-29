def format_row(values):
	cells = [f"{min(v,99):2}" for v in values]   
	return " ".join(cells)

	"""
	cells = []
	for v in values:
		capped = min(v,99)
		cells.append(f"{capped:2}")
	"""

def show(lcd, temps, rain):
	first = format_row(temps)
	second = format_row(rain)
	lcd.cursor_pos = (0,0)
	lcd.write_string(first)
	lcd.cursor_pos = (1,0)
	lcd.write_string(second)

if __name__ == "__main__":
	from RPLCD.gpio import CharLCD
	from RPi import GPIO
	print(format_row([10, 9, 8, 7, 7]))
	print(format_row([0, 0, 8, 33, 77]))
	print(format_row([-2, 0, 5, 100, 100]))

	lcd = CharLCD(numbering_mode=GPIO.BCM, cols=16, rows=2, pin_rs=25,
                pin_e=24, pins_data=[23,17,18,22])

	show(lcd, [10,9,8,7,7], [0,0,8,33,77])
