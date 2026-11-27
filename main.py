def binary_conversion(number):
    if number == 0:
        return '0'

    binary_number = ''
    remainder = number
    while number != 0:
        number = number // 2
        remainder = remainder - (number * 2)

        binary_number += str(remainder)
        remainder = number
    return binary_number[::-1]

number = int(input())
result = binary_conversion(number)

print(result)