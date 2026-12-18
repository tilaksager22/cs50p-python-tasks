import os
import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    input_path = sys.argv[1]
    output_path = sys.argv[2]

    valid_exts = {".jpg", ".jpeg", ".png"}
    in_ext = os.path.splitext(input_path)[1].lower()
    out_ext = os.path.splitext(output_path)[1].lower()

    if in_ext not in valid_exts:
        sys.exit("Invalid input")
    if out_ext not in valid_exts:
        sys.exit("Invalid output")
    if in_ext != out_ext:
        sys.exit("Input and output have different extensions")

    try:
        photo = Image.open(input_path)
    except FileNotFoundError:
        sys.exit("Input does not exist")

    shirt = Image.open("shirt.png")
    fitted = ImageOps.fit(photo, shirt.size)
    fitted.paste(shirt, shirt)
    fitted.save(output_path)


if __name__ == "__main__":
    main()
