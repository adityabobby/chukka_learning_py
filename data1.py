import pandas as pd

pd = pd.read_csv('data.csv')
print(pd)
#to get to know how many rows and columns are there in the data
print(pd.shape)
#to get the column names in the data
print(pd.columns)