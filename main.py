from password_generator import PasswordGenerator
from config import PasswordConfig
from utils import get_bool_input


def main():
    print("Password Generator (OOP)")

    try:
        length = int(input("Enter password length: "))
    except ValueError:
        print("Invalid number")
        return

    use_lower = get_bool_input("Use lowercase? (y/n): ")
    use_upper = get_bool_input("Use uppercase? (y/n): ")
    use_digits = get_bool_input("Use digits? (y/n): ")
    use_symbols = get_bool_input("Use symbols? (y/n): ")

    try:
        config = PasswordConfig(
            length,
            use_lower,
            use_upper,
            use_digits,
            use_symbols
        )

        generator = PasswordGenerator(config)
        password = generator.generate()

        print(f"Generated password: {password}")

    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
