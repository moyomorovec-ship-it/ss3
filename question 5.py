
    try:
        result = numerator / denominator
        return result
        
    except ZeroDivisionError:
        print(f"Error: Division by zero is not allowed. Cannot divide {numerator} by 0.")
        return None
        
    except TypeError as e:
        print(f"Error: Invalid input types. Both numerator and denominator must be numbers.")
        print(f"Details: {e}")
        return None
        
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None

# Test function with various cases
def test_division():
    """Test the divide_numbers function with different scenarios."""
    
    print("Testing Division Function")
    print("=" * 40)
    
    # Test cases
    test_cases = [
        (10, 2),           # Normal division
        (15, 3),           # Normal division
        (5, 0),            # Division by zero
        (10, "2"),         # Invalid type (string denominator)
        ("10", 2),         # Invalid type (string numerator)
        (8.5, 2),          # Float division
        (10, 0.5),         # Division by float
        (15, "abc"),       # Invalid type
        (20, 4),           # Normal division
    ]
    
    for i, (num, den) in enumerate(test_cases, 1):
        print(f"\nTest {i}: {num} / {den}")
        print("-" * 20)
        result = divide_numbers(num, den)
        
        if result is not None:
            print(f"Result: {result}")
        else:
            print("Division failed.")
