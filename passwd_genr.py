import secrets
import string


def get_password_length() -> int:
    while True:
        try:
            length = int(input("Enter the password length needed: "))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if length < 6:
            print("Password length should be at least 6 characters.")
            continue

        return length


def generate_password(length: int) -> str:
    letters = string.ascii_letters
    digits = string.digits
    symbols = "!@#$%^&*?/"

    required_characters = [
        secrets.choice(letters),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    all_characters = letters + digits + symbols
    remaining_characters = [
        secrets.choice(all_characters)
        for _ in range(length - len(required_characters))
    ]

    password_characters = required_characters + remaining_characters
    secrets.SystemRandom().shuffle(password_characters)

    return "".join(password_characters)


print("==============================================")
print("         Password Generator by Parth          ")
print("==============================================")

password_length = get_password_length()
print(f"\nYour password: {generate_password(password_length)}")
