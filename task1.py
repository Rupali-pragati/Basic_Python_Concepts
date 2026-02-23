# read_file.py
try:
    with open("sample.txt", "r") as file:
        for line in file:
            print(line.strip())
except FileNotFoundError:
    # Step 2: Handle error if file does not exist
    print("Error: The file 'sample.txt' does not exist.")