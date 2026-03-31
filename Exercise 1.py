#Print the first and last five rows from dataset

import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')


print(auto_data.head(10))
print(auto_data.tail(10))
