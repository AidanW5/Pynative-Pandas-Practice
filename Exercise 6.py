#Return each companies highest price car


import pandas as pd 

auto_data = pd.read_csv('./Automobile_data.csv')

car_manufacturer = auto_data.groupby('company')

print(car_manufacturer['price'].max())