def convert(text):
    return text.replace(":)", "\U0001f642").replace(":(", "\U0001f641")


def main():
    user_input = input()
    print(convert(user_input))


main()
