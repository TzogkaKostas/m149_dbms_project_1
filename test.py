import pandas as pd

file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
file_path = "../data_project_1/" + file_name
# file_path = "./temp.csv"


df = pd.read_csv(file_path)

for value in df['TIME OCC'].values:
    print(value)



