import pandas as pd

data = pd.read_csv('people100.csv')
print(data)
#to get to know the unique values in the column Sex
sex_values = data['Sex'].unique().tolist()
print(sex_values)
#to get to know the list when we filter the data with sex as male
male_data = data[data['Sex']=='Male']
print(male_data)
print(male_data.shape)

#to keep only few columns from the entire data and keep in a csv file
new_data=data[['User Id', 'First Name', 'Last Name']]
print(new_data)
new_data.to_csv('people101.csv',index=False)

