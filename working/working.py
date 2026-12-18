import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^(\d{1,2})(?::(\d{2}))? (AM|PM) to (\d{1,2})(?::(\d{2}))? (AM|PM)$"
    match = re.fullmatch(pattern, s.strip())
    if not match:
        raise ValueError("Invalid time format")

    start_h, start_m, start_period, end_h, end_m, end_period = match.groups()
    start_24 = to_24_hour(int(start_h), int(start_m) if start_m is not None else 0, start_period)
    end_24 = to_24_hour(int(end_h), int(end_m) if end_m is not None else 0, end_period)

    return f"{start_24} to {end_24}"


def to_24_hour(hour, minute, period):
    if not (1 <= hour <= 12) or not (0 <= minute <= 59):
        raise ValueError("Invalid hour or minute")

    if period == "AM":
        hour24 = 0 if hour == 12 else hour
    elif period == "PM":
        hour24 = 12 if hour == 12 else hour + 12
    else:
        raise ValueError("Invalid period")

    return f"{hour24:02}:{minute:02}"


if __name__ == "__main__":
    main()
