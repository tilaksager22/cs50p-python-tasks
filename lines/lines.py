
import sys


def main():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")

    filename = sys.argv[1]
    if not filename.endswith(".py"):
        sys.exit("Not a Python file")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            loc = 0
            for line in file:
                stripped = line.lstrip()
                if stripped == "" or stripped.startswith("#"):
                    continue
                loc += 1
        print(loc)
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
