
def get_valid_number():
    """
    Continuously prompt the user for a valid number until one is provided.
    
    Returns:
    float: The valid number entered by the user
    """
    while True:
        try:
            user_input = input("Please enter a number: ")
            number = float(user_input)
            return number
        except ValueError:
            print(f"Error: '{user_input}' is not a valid number. Please try again.")

# Main program
if __name__ == "__main__":
    number = get_valid_number()
    print(f"Success! You entered: {number}")