#Sort all cars by price


import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')


print(auto_data.sort_values('price', ascending=False))