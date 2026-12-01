def binary_conversion(number, toBase):
    if number == 0:
        return '0'

    if toBase == 2:
        binary_number = ''
        remainder = number
        while number != 0:
            number = number // 2
            remainder = remainder - (number * 2)
            binary_number += str(remainder)
            remainder = number
        return binary_number[::-1]

    elif toBase == 8:
        binary_number = ''
        remainder = number
        while number != 0:
            number = number // 8
            remainder = remainder - (number * 8)
            binary_number += str(remainder)
            remainder = number
        return binary_number[::-1]

    elif toBase == 16:
        binary_number = ''
        remainder = number
        symbols = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
                   "A", "B", "C", "D", "E", "F"]
        while number != 0:
            number = number // 16
            remainder = remainder - (number * 16)
            binary_number += symbols[remainder]
            remainder = number
        return binary_number[::-1]

number = int(input("Введите число: "))
fromBase = int(input("Из какой системы счисления? (2/8/10/16): "))
toBase = int(input("В какую систему перевести? (2/8/10/16): "))

if fromBase == 10:
    result = binary_conversion(number, toBase)


print(f"{number} ({fromBase}) → {result} ({toBase})")