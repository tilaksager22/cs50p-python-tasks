import sys
import requests


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing command-line argument")

    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get("https://api.coincap.io/v2/assets/bitcoin", timeout=10)
        response.raise_for_status()
        data = response.json()
        rate = float(data["data"]["priceUsd"])
    except (requests.RequestException, KeyError, TypeError, ValueError):
        sys.exit("Could not fetch Bitcoin price")

    total = amount * rate
    print(f"${total:,.4f}")


if __name__ == "__main__":
    main()
