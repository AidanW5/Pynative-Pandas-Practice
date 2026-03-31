#Print all data from Toyota


import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')

print(auto_data[auto_data['company']=='toyota'])



#Another way
car_manufacturer = auto_data.groupby('company')

toyota_cars = car_manufacturer.get_group('toyota')

print(toyota_cars)