#Create two data frames for German and Japanese cars


import pandas as pd

German_cars = {'Company': ['Ford', 'Mercedes', 'BMW', 'Audi'], 'Price': [23845, 171995, 135925, 71400]}
german_df = pd.DataFrame.from_dict(German_cars)

Japanese_cars = {'Company': ['Toyota', 'Honda', 'Nissan', 'Mitsubishi '], 'Price': [29995, 23600, 61500 , 58900]}
japanese_df = pd.DataFrame.from_dict(Japanese_cars)

cars_df = pd.concat([german_df, japanese_df], keys=['Germany', 'Japan'])
print(cars_df)


