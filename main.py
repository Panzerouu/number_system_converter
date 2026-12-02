def binary_conversion(number, toBase):
    number = int(number)
    if number == 0:
        return '0'

    binary_number = ''
    remainder = number
    symbols = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
               "A", "B", "C", "D", "E", "F"]

    while number != 0:
        number = number // toBase
        remainder = remainder % toBase
        binary_number += symbols[remainder]
        remainder = number
    return binary_number[::-1]

def digit_conversion(number, fromBase):
    binary_number = 0
    symbols = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9",
               "A", "B", "C", "D", "E", "F"]
    values = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9,
              10, 11, 12, 13, 14, 15]
    cnt = 0

    for i in range(len(number), 0, -1):
        index = symbols.index(number[i - 1])
        binary_number += values[index] * fromBase**cnt
        cnt += 1
    return binary_number

def main():
    while True:
        try:
            number = input("Введите число: ")
            fromBase = int(input("Из какой системы счисления? (2/8/10/16): "))
            toBase = int(input("В какую систему перевести? (2/8/10/16): "))

            symbols = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9',
                        'A', 'B', 'C', 'D', 'E', 'F']
            VALID_BASES = (2, 8, 10, 16)
            flag = False

            for char in number:
                if (fromBase in VALID_BASES and
                    char in symbols[:fromBase]
                ):
                    continue
                else:
                    print("Введено некорректное число")
                    flag = True
                    break

            if flag:
                continue

            if (fromBase not in VALID_BASES or
                toBase not in VALID_BASES
            ):
                print("Введена некорректная система счисления")
                continue

            if fromBase == 10:
                result = binary_conversion(number, toBase)
            elif fromBase in [2, 8, 16] and toBase == 10:
                result = digit_conversion(number, fromBase)
            else:
                pre_result = digit_conversion(number, fromBase)
                result = binary_conversion(pre_result, toBase)

            print(f"{number} ({fromBase}) → {result} ({toBase})")
            break
        except ValueError:
            print("Систему счисления только в числах")


if __name__ == "__main__":
    main()