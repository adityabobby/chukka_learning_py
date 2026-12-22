import pandas as pd

people_updated_df=pd.read_csv('people_10.csv')
print(people_updated_df)

#to remove the duplicates if the entire row is matching
people_updated_df=people_updated_df.drop_duplicates()

print(people_updated_df)

#to remove the complete if you see any duplicates in a row 
people_updated_df=people_updated_df.drop_duplicates(subset='Index')
print(people_updated_df)

#to drop the rows when any row data is empty


people_updated_df.to_csv('people_update_10.csv',index=False)