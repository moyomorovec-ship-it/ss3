
import requests

# Basic GET request
response = requests.get('https://api.example.com/data')

# Check if request was successful
if response.status_code == 200:
    data = response.json()  # Parse JSON response
    print(data)
else:
    print(f"Error: {response.status_code}")