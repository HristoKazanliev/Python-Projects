# with open("weather_data.csv") as data_file:
#     data = data_file.readlines()
#     print(data)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperatures = []
#     for row in data:
#         if row[1].isdigit():
#             temperatures.append(int(row[1]))
#
#         print(row)
# print(temperatures)

import pandas

#data = pandas.read_csv("weather_data.csv")
#print(data)
#print(data["temp"])

# data_dict = data.to_dict()
# #print(data_dict)
#
# temp_list = data["temp"].tolist()
#print(temp_list)

#avg = 0
# for temp in temp_list:
#     avg += temp
# avg /= len(temp_list)

#avg = sum(temp_list) / len(temp_list)
# print(f"{avg:.2f}")
# print(data["temp"].mean())

#print(data["temp"].max())
#print(data["temp"].min())

# Get data in columns
# print(data["condition"])
# print(data.condition)

# Get data in row
# print(data[data.day == "Monday"])
#
# print(data[data.temp == data["temp"].max()])
#
# monday = data[data.day == "Monday"]
# print(monday.condition)

# monday_temp = monday.temp[0]
# monday_temp_f = monday.temp * 9/5 + 32
# print(monday_temp)
# print(monday_temp_f)

# Create dataframe
data_dict = {
    "students": ["Ally", "James", "Angela"],
    "scores": [76, 54, 89]
}

data = pandas.DataFrame(data_dict)
print(data)
data.to_csv("students.csv")

