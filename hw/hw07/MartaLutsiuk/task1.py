def comparison_of_two_numbers (num1: int, num2: int ):
    """
    This function returns the larger number,
     if the numbers are equals,
     the function return one of them.
     """
    if num1 > num2:
        return num1
    else:
        return num2

print(comparison_of_two_numbers.__doc__)
print(comparison_of_two_numbers(20, 16))
print(comparison_of_two_numbers(45,54))
print(comparison_of_two_numbers(3,3))