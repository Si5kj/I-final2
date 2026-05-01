def has_digit(password):
    return any(i.isdigit() for i in password)


def is_very_long(password):
    return len(password) > 12


def has_letters(password):
    return any(i.isalpha() for i in password)


def has_lower_letters(password):
    return any(i.islower() for i in password)


def has_symbols(password):
    return any(not i.isdigit() and not i.isalpha() for i in password)


def main():
    password = input("Введите пароль: ")
    print(password)

    checks = [
        is_very_long,
        has_digit,
        has_letters,
        has_upper_letters,
        has_lower_letters,
        has_symbols,
    ]

    score = 0
    for check in checks:
        if check(password):
            score += 2

    print("Рейтинг пароля:", score)


if __name__ == "__main__":
    main()

















