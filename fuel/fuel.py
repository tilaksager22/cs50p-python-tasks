def main():
    while True:
        fraction = input("Fraction: ")
        try:
            percentage = convert(fraction)
            print(gauge(percentage))
            break
        except (ValueError, ZeroDivisionError):
            pass


def convert(fraction):
    parts = fraction.split("/")
    if len(parts) != 2:
        raise ValueError("Invalid fraction format")

    x = int(parts[0])
    y = int(parts[1])

    if y == 0:
        raise ZeroDivisionError("Denominator cannot be zero")

    if x < 0 or y < 0 or x > y:
        raise ValueError("Invalid numerator or denominator")

    return round((x / y) * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
    