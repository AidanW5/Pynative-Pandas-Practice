#Count total cars per company


import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')    

car_manufacturer = auto_data.groupby('company')

total_cars = car_manufacturer['company'].count()

print(total_cars)


#Another way 

print(auto_data['company'].value_counts())