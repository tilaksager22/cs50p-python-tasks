import csv
import sys


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    rows_out = []
    try:
        with open(input_path, "r", encoding="utf-8", newline="") as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                last_name, first_name = [part.strip() for part in row["name"].split(",", 1)]
                rows_out.append({
                    "first": first_name,
                    "last": last_name,
                    "house": row["house"].strip(),
                })
    except FileNotFoundError:
        sys.exit(f"Could not read {input_path}")

    with open(output_path, "w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["first", "last", "house"])
        writer.writeheader()
        writer.writerows(rows_out)


if __name__ == "__main__":
    main()
