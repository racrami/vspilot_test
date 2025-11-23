from datetime import date


def prompt_int(message: str) -> int:
	"""Prompt repeatedly until the user provides a valid integer."""
	while True:
		raw = input(message)
		try:
			return int(raw)
		except ValueError:
			print("Please enter a number.")


def collect_birth_date() -> date:
	"""Collect a valid birth date from the user via prompts."""
	while True:
		year = prompt_int("Birth year (e.g. 1990): ")
		month = prompt_int("Birth month (1-12): ")
		day = prompt_int("Birth day (1-31): ")
		try:
			return date(year, month, day)
		except ValueError as exc:
			print(f"That is not a real date: {exc}. Please try again.\n")


def zodiac_sign(birth_date: date) -> str:
	"""Return the Western zodiac sign for the given date."""
	# Boundaries encode the first day a sign takes effect; the preceding sign remains otherwise.
	boundaries = [
		((1, 20), "Aquarius"),
		((2, 19), "Pisces"),
		((3, 21), "Aries"),
		((4, 20), "Taurus"),
		((5, 21), "Gemini"),
		((6, 21), "Cancer"),
		((7, 23), "Leo"),
		((8, 23), "Virgo"),
		((9, 23), "Libra"),
		((10, 23), "Scorpio"),
		((11, 22), "Sagittarius"),
		((12, 22), "Capricorn"),
	]
	sign = "Capricorn"
	for (month, day), candidate in boundaries:
		if (birth_date.month, birth_date.day) < (month, day):
			return sign
		sign = candidate
	return sign


def season_name(birth_date: date) -> str:
	"""Return the meteorological season for the Northern Hemisphere."""
	# Dates align with astronomical events (equinoxes/solstices) for an easy-to-read mapping.
	year = birth_date.year
	boundaries = [
		(date(year, 3, 20), "Spring"),
		(date(year, 6, 21), "Summer"),
		(date(year, 9, 23), "Autumn"),
		(date(year, 12, 21), "Winter"),
	]
	season = "Winter"
	for boundary, name in boundaries:
		if birth_date < boundary:
			return season
		season = name
	return season


def main() -> None:
	# Collect user input once and derive all related facts from that canonical date.
	birth_date = collect_birth_date()
	weekday = birth_date.strftime("%A")
	sign = zodiac_sign(birth_date)
	season = season_name(birth_date)

	print(f"You were born on a {weekday}.")
	print(f"Horoscope sign: {sign}.")
	print(f"Season: {season}.")


if __name__ == "__main__":
	main()
