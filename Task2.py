# write_append_file.py
user_input = input("Enter some data: ")
with open("output.txt", "w") as file:
    file.write(user_input + "\n")

#  Appending additional data
with open("output.txt", "a") as file:
    file.write("This is appended data.\n")

# display final content
with open("output.txt", "r") as file:
    content = file.read()
    print("Final content of output.txt:\n")
    print(content)