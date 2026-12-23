# import csv
#
# with open("weather_data.csv") as weather_data:
#     data = csv.reader(weather_data)
#     temperatures = []
#     for day in data:
#         if day[1] != "temp":
#             temperatures.append(int(day[1]))
#         print(day)
#         print(temperatures)



# import pandas
#
# data = pandas.read_csv("weather_data.csv")
#
# data_dict = pandas.DataFrame(data.to_dict())
# temp_list = pandas.Series(data["temp"].to_list())
#
# monday = data[data.day == "Monday"]
# print((monday["temp"])*1.8+32)
#
# print(data_dict.empty)
# print(temp_list.mean())
# print(temp_list.max())



import pandas

data = pandas.read_csv("Squirrel_Data.csv")
primary_color = data["Primary Fur Color"]

num_gray = 0
num_cin = 0
num_black = 0

for color in primary_color:
    if color == "Gray":
        num_gray += 1
    elif color == "Cinnamon":
        num_cin += 1
    elif color == "Black":
        num_black += 1

colors_and_numbers = {
    "Gray": [num_gray],
    "Cinnamon": [num_cin],
    "Black": [num_black],
}

c_n = pandas.DataFrame(colors_and_numbers)

c_n.to_csv("./colors_and_numbers.csv")
print(c_n)