
# Read file
with open("test_file.txt") as file:
    content = file.read()
    print(content)

# with open("C:/Users/User/OneDrive/Desktop/test_file.txt") as file:
#     print(file.read())

# Write in file a = append
# with open("test_file.txt", mode="a") as file:
#     file.write("\nNew text.")
#
# # Write new file
# with open("new_file.txt", mode="w") as file:
#     file.write("New text.")