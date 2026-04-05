import requests

try:
    # API call
    response = requests.get("https://jsonplaceholder.typicode.com/posts")
    data = response.json()

    # Write data to file
    with open("python_notes.txt", "w") as file:
        for item in data[:5]:
            file.write(f"Title: {item['title']}\n")
            file.write(f"Body: {item['body']}\n\n")

    print("Data written to python_notes.txt")

except Exception as e:
    # Log error
    with open("error_log.txt", "w") as error_file:
        error_file.write(str(e))

    print("Error occurred. Check error_log.txt")
