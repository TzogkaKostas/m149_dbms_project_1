import pandas as pd
from numpy import nan

file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
file_path = "../data_project_1/" + file_name
# file_path = "./temp.csv"
file_path = "./temp10000.csv"


df = pd.read_csv(file_path)

df = df.replace(float('nan'), None)

print(df.dtypes)
print(df.iloc[0])
print("\n"*10)

df = df[df['Mocodes'].notna()]

df['Mocodes'] = df['Mocodes'].str.split()
exploded_df = df.explode('Mocodes')
data = exploded_df[['DR_NO', 'Mocodes']].values

# print(data)

for index, row in exploded_df.iterrows():
    mocodes = row['Mocodes']
    if mocodes and len(mocodes) != 4:
        print(row)


exit()

i = 0
data = []
for index, row in df.iterrows():
    dr_no = row['DR_NO']
    mocodes = row['Mocodes']

    if mocodes == None:
        continue

    for mocode in mocodes.split():
        print(dr_no, mocode)
        data.append([dr_no, mocode])


print(data)



# print(df.iloc[196651])




