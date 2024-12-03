import pandas as pd
from numpy import nan
import sys


def get_data_file():
    folder_name = "../../data_project_1/"
    file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
    file_name = "Crime_Data_from_2020_to_Present_20241203.csv"
    file_path = folder_name + file_name
    file_path_100 = folder_name + "temp_100.csv"
    file_path_10000 = folder_name + "temp_10000.csv"

    files = [file_path, file_path_100, file_path_10000]

    selected_file = file_path_100

    if (len(sys.argv) > 1):
        selected_file = files[int(sys.argv[1])]

    return selected_file


data_file = get_data_file()
print(data_file)


df = pd.read_csv(data_file)

print(df)

res = df.loc[df['DR_NO'] == 201810575]
# res = df.loc[df['DR_NO'].duplicated()]

print(res)

exit()

# df = df.replace(float('nan'), None)

print(df.dtypes)
# # print(df.iloc[0])
# print("\n"*10)


# print(df.iloc[0][['DR_NO', 'Crm Cd', 'Crm Cd 1', 'Crm Cd 2']])
# print(df.iloc[1][['DR_NO', 'Crm Cd', 'Crm Cd 1', 'Crm Cd 2']])
# exit()


for index, row in df.iterrows():
    entry = row['DR_NO']
    if entry == '202112404':
        print(row)
        break


# print(df.iloc[196651])




