import pandas as pd
from numpy import nan

file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
file_path = "../data_project_1/" + file_name
# file_path = "./temp.csv"
# file_path = "./temp10000.csv"


df = pd.read_csv(file_path)

df = df.replace(float('nan'), None)

print(df.dtypes)
# print(df.iloc[0])

i = 0
for index, row in df.iterrows():
    entry = row['Crm Cd']
    entry2 = row['Crm Cd 1']
    if entry != entry2:
        print(row)
        # print(row['Status Desc'])
        # print(entry, entry2)
        # break
        i += 1

print(i)



# print(df.iloc[196651])




