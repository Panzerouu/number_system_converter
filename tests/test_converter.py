from main import binary_conversion, digit_conversion

def test_decimal_conversion():
    assert binary_conversion(255, 2) == "11111111"
    assert binary_conversion(255, 8) == "377"
    assert binary_conversion(255, 16) == "FF"

