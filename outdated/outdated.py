months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December",
]

while True:
    date = input("Date: ").strip()

    try:
        if "/" in date:
            month_str, day_str, year_str = date.split("/")
            month = int(month_str)
            day = int(day_str)
            year = int(year_str)
        elif "," in date:
            month_day, year_str = date.split(",")
            month_name, day_str = month_day.strip().split(" ")
            month = months.index(month_name.title()) + 1
            day = int(day_str)
            year = int(year_str.strip())
        else:
            continue

        if 1 <= month <= 12 and 1 <= day <= 31:
            print(f"{year}-{month:02}-{day:02}")
            break
    except (ValueError, IndexError):
        pass
