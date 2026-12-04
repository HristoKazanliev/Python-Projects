# List Comprehension
# numbers = [1, 2, 3]
# new_list = [n +1 for n in numbers]
# print(new_list)
#
# name = "Ivan Ivanov"
# letters_list = [letter for letter in name]
# print(letters_list)
#
# range_list = [num * 2 for num in range(1, 5)]
# print(range_list)

# names = ['Alex', 'Beth', 'Caroline', 'Dave', 'Eleanor', 'Freddie']
# short_names = [name for name in names if len(name) < 5]
# print(short_names)
# long_names = [name.upper() for name in names if len(name) > 5]
# print(long_names)

# Squaring Numbers
numbers = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
squared_numbers = [num * num for num in numbers]
print(squared_numbers)

# Filtering Even Numbers
list_of_strings = ['9', '0', '32', '8', '2', '8', '64', '29', '42', '99']
numbers = [int(num) for num in list_of_strings]
result = [num for num in numbers if num % 2 == 0]
print(result)

# Data Overlap
with open("file1.txt") as data1, open("file2.txt") as data2:
    file1 = data1.readlines()
    file2 = data2.readlines()


result = [int(num) for num in file1 if num in file2]

print(result)
