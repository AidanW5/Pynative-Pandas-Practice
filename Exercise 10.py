#Merge two data frames given

import pandas as pd


Car_Price = {'Company': ['Toyota', 'Honda', 'BMV', 'Audi'], 'Price': [23845, 17995, 135925 , 71400]}

Car_horsepower = {'Company': ['Toyota', 'Honda', 'BMV', 'Audi'], 'horsepower': [141, 80, 182 , 160]}

price_df = pd.DataFrame.from_dict(Car_Price)

horsepower_df = pd.DataFrame.from_dict(Car_horsepower)

car_df = pd.merge(price_df, horsepower_df, on='Company')

print(car_df)
