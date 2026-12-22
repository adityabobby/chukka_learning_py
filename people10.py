import pandas as pd

people_df=pd.read_csv('people10.csv')
print(people_df)

#to remove the rows if the data is empty
people_df=people_df.dropna()
print(people_df)



#to convert to numeric
people_df['Index']=pd.to_numeric(people_df['Index'])



#to add the data in another csv
people_df.to_csv('people_10.csv',index=False)

