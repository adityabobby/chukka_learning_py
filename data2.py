import pandas as pd

data={
    "id":[1,2,3,4,5],
    "name":["A","B","C","D","E"],
    "age":[20,21,22,23,24]
}

df=pd.DataFrame(data)
print(df)
df.to_csv('data2.csv',index=False)