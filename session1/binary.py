def convert_to_binary(num):
    """
    Convert a number to its binary representation.
    
    Args:
        num: An integer to convert to binary
        
    Returns:
        A string representing the binary form of the number
    """
    if not isinstance(num, int):
        raise TypeError("number must be an integer")
    
    if num == 0:
        return "0"
    
    binary = ""
    is_negative = num < 0
    num = abs(num)
    
    while num > 0:
        binary = str(num % 2) + binary
        print(f"Current number: {num}, Binary so far: {binary}")  # Debug statement
        num //= 2
    
    if is_negative:
        binary = "-" + binary
    
    return binary

print(convert_to_binary(10))  # Output: '1010'
print(convert_to_binary(-5))  # Output: '-101'
print(convert_to_binary(0))   # Output: '0'
print(convert_to_binary(255)) # Output: '11111111'

def convert_from_binary(binary_str):
    """
    Convert a binary string to an integer.

    Args:
        binary_str: A string representing a binary number, optionally prefixed with '-' for negative values.

    Returns:
        An integer represented by the binary string.
    """
    if not isinstance(binary_str, str):
        raise TypeError("binary_str must be a string")
    if binary_str == "":
        raise ValueError("binary_str cannot be empty")
    if binary_str.startswith("-"):
        return -convert_from_binary(binary_str[1:])

    value = 0
    for digit in binary_str:
        if digit not in ("0", "1"):
            raise ValueError("binary_str must contain only '0' and '1'")
        value = value * 2 + int(digit)
        print(f"Current digit: {digit}, Value so far: {value}")  # Debug statement

    return value

print(convert_from_binary('1010'))  # Output: 10
print(convert_from_binary('-101'))  # Output: -5
print(convert_from_binary('11100'))     # Output: 28