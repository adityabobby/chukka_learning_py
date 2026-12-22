import pandas as pd

people_df=pd.read_csv('people10.csv')
print(people_df)

#to fill the empty row with 0
people_df['Index']=people_df['Index'].fillna(0)
print(people_df)

#to remove the rows which are empty absed on the columns
people_df=people_df.dropna(subset='Index')
print(people_df)
