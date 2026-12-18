
import inflect

p = inflect.engine()
names = []

while True:
    try:
        name = input("Name: ").strip()
        if name:
            names.append(name)
    except EOFError:
        print()
        break

if names:
    print(f"Adieu, adieu, to {p.join(names)}")
