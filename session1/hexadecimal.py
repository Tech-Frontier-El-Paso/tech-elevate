def to_hex(number):
    """Convert an integer to its hexadecimal representation.

    The returned string uses lowercase letters and does not include the "0x" prefix.
    """
    if not isinstance(number, int):
        raise TypeError("number must be an integer")

    if number == 0:
        return "0"

    sign = "-" if number < 0 else ""
    number = abs(number)
    digits = "0123456789abcdef"
    result = []

    while number:
        result.append(digits[number % 16])
        number //= 16

    return sign + "".join(reversed(result))

print(to_hex(255))  # Output: 'ff'
print(to_hex(-255)) # Output: '-ff'
print(to_hex(0))   # Output: '0'