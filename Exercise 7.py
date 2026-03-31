#Find average mileage of each car company


import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')

car_manufacturer = auto_data.groupby('company')

print(car_manufacturer['average-mileage'].mean())