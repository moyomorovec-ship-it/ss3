# Write names to a file
def write_names_to_file(filename, names):
    """
    Write a list of names to a file, each on a new line.
    
    Parameters:
    filename (str): The name of the file to write to
    names (list): List of names to write to the file
    """
    with open(filename, 'w') as file:
        for name in names:
            file.write(name + '\n')
    print(f"Successfully wrote {len(names)} names to {filename}")

# Read names from a file and print them
def read_names_from_file(filename):
    """
    Read names from a file and print each name to the console.
    
    Parameters:
    filename (str): The name of the file to read from
    """
    try:
        with open(filename, 'r') as file:
            names = file.readlines()
        
        print(f"\nNames read from {filename}:")
        print("-" * 30)
        for i, name in enumerate(names, 1):
            print(f"{i}. {name.strip()}")
            
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")