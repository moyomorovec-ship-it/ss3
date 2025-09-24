def classify_number(num):
    """
    Classifies an integer as Positive, Negative, or Zero.
    
    Args:
        num (int): The number to classify
        
    Returns:
        str: "Positive", "Negative", or "Zero"
    """
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# Main program with while loop for user input
while True:
    try:
        user_input = input("Enter an integer (or 'quit' to exit): ")
        
        # Allow user to exit the loop
        if user_input.lower() == 'quit':
            print("Goodbye!")
            break
        
        # Convert input to integer and classify
        number = int(user_input)
        result = classify_number(number)
        print(f"The number {number} is {result}")
        
    except ValueError:
        print("Invalid input! Please enter a valid integer.")