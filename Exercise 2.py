#Clean data set (?, n.a.n, NaN) and update csv file

import pandas as pd

auto_data = pd.read_csv('./Automobile_data.csv')

auto_data.fillna(0)