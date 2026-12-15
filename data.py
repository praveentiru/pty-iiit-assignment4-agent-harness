# Dictionaries that act as data for the tool

import csv

def get_data():
    data_files = ["aircraft.csv", "airports.csv", "flights.csv", "gates.csv", "maintenance.csv", "passengers.csv", "weather.csv"]
    data_dict = []
    for data_file in data_files:
        file_location = "./data/" + data_file
        with open(file_location, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            data = list(reader)
            data_dict.append(data)
    all_data = {
        "aircraft": data_dict[0],
        "airports": data_dict[1],
        "flights": data_dict[2],
        "gates": data_dict[3],
        "maintenance": data_dict[4],
        "passengers": data_dict[5],
        "weather": data_dict[6]
    }
    return all_data
