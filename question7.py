class NegativeNumberError(Exception):
    """Custom exception for negative numbers"""
    pass

def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Number cannot be negative")
    return f"{number} is positive":



