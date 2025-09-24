import re

# I. Extract email addresses from text
def extract_emails(text):
    email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return re.findall(email_pattern, text)

# II. Validate date in YYYY-MM-DD format
def validate_date(date_string):
    date_pattern = r'^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12][0-9]|3[01])$'
    return bool(re.match(date_pattern, date_string))

# III. Replace all occurrences of a word
def replace_word(text, old_word, new_word):
    return re.sub(r'\b' + re.escape(old_word) + r'\b', new_word, text)

# IV. Split string by non-alphanumeric characters
def split_by_non_alphanumeric(text):
    return re.split(r'[^A-Za-z0-9]+', text)

# Demonstration
if __name__ == "__main__":
    # I. Email extraction
    sample_text = "Contact us at info@example.com or support@company.org for help."
    print("Emails found:", extract_emails(sample_text))
    
    # II. Date validation
    dates = ["2024-03-15", "2024-13-01", "2024-02-30"]
    for date in dates:
        print(f"{date}: {'Valid' if validate_date(date) else 'Invalid'}")
    
    # III. Word replacement
    text = "The cat sat on the mat. Cat is cute."
    print("After replacement:", replace_word(text, "cat", "dog"))
    
    # IV. Split by non-alphanumeric
    test_string = "Hello, world! How are you? 123-test."
    print("Split result:", split_by_non_alphanumeric(test_string))