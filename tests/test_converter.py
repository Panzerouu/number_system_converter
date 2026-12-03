from main import decimal_to_base, base_to_decimal

def test_decimal_conversion():
    assert decimal_to_base(255, 2) == "11111111"
    assert decimal_to_base(255, 8) == "377"
    assert decimal_to_base(255, 16) == "FF"
    #Ноль
    assert decimal_to_base(0,8) == "0"
    #Единица и числа около границы системы
    assert decimal_to_base(8, 8) == "10"
    assert decimal_to_base(16, 16) == "10"
    assert decimal_to_base(2, 2) == "10"
    #Число, равное основанию минус один
    assert decimal_to_base(1, 2) == "1"
    assert decimal_to_base(7, 8) == "7"
    assert decimal_to_base(15, 16) == "F"
    #Большие числа
    assert decimal_to_base(1208190, 16) == "126F7E"
    assert decimal_to_base(21498325, 2) == "1010010000000100111010101"
    assert decimal_to_base(12897482, 8) == "61146312"

def test_base_conversation():
    assert base_to_decimal('11111111', 2) == 255
    assert base_to_decimal('377', 8) == 255
    assert base_to_decimal('FF', 16) == 255
    assert base_to_decimal('0', 8) == 0
    assert base_to_decimal('0', 16) == 0
    assert base_to_decimal('0010', 8) == 8
    assert base_to_decimal('ff', 10) == 165



