import pandas as pd

df = pd.read_csv('size.csv')
print(df)
print(df.columns)
print(df.head)
df1=df[['Size']]
df1.to_csv('size1.csv',index=False)
