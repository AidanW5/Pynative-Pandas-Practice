#Find the most expensive car company


import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')

auto_price = auto_data.sort_values('price', ascending=False)

print(auto_price.head(1))



#Another way

auto_data = auto_data [['company','price']][auto_data.price==auto_data['price'].max()]

