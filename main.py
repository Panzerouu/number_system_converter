DIGITS = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
           'A', 'B', 'C', 'D', 'E', 'F')
VALID_BASES = (2, 8, 10, 16)

def decimal_to_base(number, to_base):
    number = int(number)
    if number == 0:
        return '0'

    digits = ''
    remainder = number

    while number != 0:
        number = number // to_base
        remainder = remainder % to_base
        digits += DIGITS[remainder]
        remainder = number
    return digits[::-1]

def base_to_decimal(number, from_base):
    decimal_value = 0
    power = 0

    for i in range(len(number), 0, -1):
        digit_value = DIGITS.index(number.upper()[i - 1])
        decimal_value += digit_value * from_base**power
        power += 1
    return decimal_value

def main():
    while True:
        try:
            number_text = input("Введите число: ").upper().strip()

            if '-' in number_text:
                print('Ошибка: отрицательные числа пока не поддерживаются.')
                print()
                continue
            elif number_text == '':
                print('Ошибка: число не введено. Попробуйте еще раз.')
                print()
                continue

            from_base = int(input("Из какой системы счисления? (2/8/10/16): "))
            to_base = int(input("В какую систему перевести? (2/8/10/16): "))
            is_invalid = False

            if (from_base not in VALID_BASES or
                to_base not in VALID_BASES
            ):
                print("Ошибка: неподдерживаемая система счисления.")
                print("Доступные основания: 2, 8, 10, 16.")
                print()
                continue

            for char in number_text:
                if char in DIGITS[:from_base]:
                    continue
                else:
                    print(f"Ошибка: число содержит недопустимые символы для системы счисления"
                          f" с основанием {from_base}.")
                    print()
                    is_invalid = True
                    break

            if is_invalid:
                continue

            if from_base == 10:
                result = decimal_to_base(number_text, to_base)
            elif from_base in [2, 8, 16] and to_base == 10:
                result = base_to_decimal(number_text, from_base)
            else:
                decimal_value = base_to_decimal(number_text, from_base)
                result = decimal_to_base(decimal_value, to_base)

            print(f"{number_text} ({from_base}) → {result} ({to_base})")
            break
        except ValueError:
            print("Ошибка: основание системы счисления должно быть целым числом.")
            print()


if __name__ == "__main__":
    main()