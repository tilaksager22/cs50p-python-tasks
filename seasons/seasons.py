from datetime import date
import re
import sys
import inflect

p = inflect.engine()


def main():
    dob_str = input("Date of Birth: ").strip()
    dob = parse_date(dob_str)
    minutes = calculate_minutes(dob, date.today())
    words = p.number_to_words(minutes, andword="").capitalize()
    print(f"{words} minutes")


def parse_date(dob_str):
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dob_str):
        sys.exit("Invalid date")

    try:
        year, month, day = map(int, dob_str.split("-"))
        return date(year, month, day)
    except ValueError:
        sys.exit("Invalid date")


def calculate_minutes(birth_date, target_date):
    days = (target_date - birth_date).days
    return days * 24 * 60


if __name__ == "__main__":
    main()
