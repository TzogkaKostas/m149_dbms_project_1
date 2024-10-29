import pandas as pd
import psycopg2
from numpy import nan

def insert_data_part_1(dataframe):
    df_columns = ["DR_NO",
                    "Date Rptd", "DATE OCC", "TIME OCC",
                    "Vict Age", "Vict Sex", "Vict Descent",
                    "LOCATION", "Cross Street", "LAT", "LON"]
    data = dataframe[df_columns].values
    db_columns = '''("dr_no",
                    "date_rptd", "date_occ", "time_occ",
                    "victim_age", "victim_sex", "victim_descent",
                    "location", "cross_street", "latitude", "longitude")'''

    cursor.execute("SET datestyle = 'MDY';")

    insert_query = "INSERT INTO report " + db_columns + \
                        " VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"

    cursor.executemany(insert_query, data)

def _insert_data_part_2(dataframe, table, df_columns, db_columns=None):
    data = dataframe[df_columns].drop_duplicates().values
    if db_columns:
        insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s)"
    else:
        insert_query = "INSERT INTO " + table + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def insert_data_part_2(df):
    _insert_data_part_2(df, 'area', ['AREA', 'AREA NAME'])
    ## crime
    _insert_data_part_2(df[df['Premis Cd'].notna()], 'premise', ['Premis Cd', 'Premis Desc'])
    _insert_data_part_2(df[df['Weapon Used Cd'].notna()], 'weapon', ['Weapon Used Cd', 'Weapon Desc'])
    ## mocode
    _insert_data_part_2(df[df['Status'].notna()], 'status', ['Status', 'Status Desc'])
    ## district

def _insert_data_part_3(dataframe, table, df_columns, db_columns):
    data = dataframe[df_columns].to_numpy().tolist()

    insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def insert_data_part_3(df):
    _insert_data_part_3(df, 'report_area',["DR_NO", "AREA"],'("report_dr_no", "area_id")')
    _insert_data_part_3(df[df['Premis Cd'].notna()], 'report_premise', ["DR_NO", "Premis Cd"], '("report_dr_no", "premise_id")')
    _insert_data_part_3(df[df['Weapon Used Cd'].notna()], 'report_weapon', ["DR_NO", "Weapon Used Cd"], '("report_dr_no", "weapon_id")')
    _insert_data_part_3(df[df['Status'].notna()], 'report_status', ["DR_NO", "Status"], '("report_dr_no", "status_id")')


file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
file_path = "../data_project_1/" + file_name
# file_path = "./temp.csv"
# file_path = "./temp10000.csv"

conn = psycopg2.connect(database="LA_crime_db",
                        host="localhost",
                        user="postgres",
                        password="admin",
                        port="5432")
cursor = conn.cursor()

df = pd.read_csv(file_path, converters={'TIME OCC': str})
# all_columns = ['DR_NO', 'Date Rptd', 'DATE OCC', 'TIME OCC', 'AREA', 'AREA NAME',
#                 'Rpt Dist No', 'Part 1-2', 'Crm Cd', 'Crm Cd Desc', 'Mocodes',
#                 'Vict Age', 'Vict Sex', 'Vict Descent', 'Premis Cd', 'Premis Desc',
#                 'Weapon Used Cd', 'Weapon Desc', 'Status', 'Status Desc', 'Crm Cd 1',
#                 'Crm Cd 2', 'Crm Cd 3', 'Crm Cd 4', 'LOCATION', 'Cross Street', 'LAT',
#                 'LON']

df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC'

df = df.replace(float('nan'), None)

print(df.dtypes)

insert_data_part_1(df)
insert_data_part_2(df)
insert_data_part_3(df)


# df_columns = ["Weapon Used Cd", "Weapon Desc"]
# df = df[df['Weapon Used Cd'].notna()]
# data = df[df_columns].drop_duplicates().values
# insert_query = "INSERT INTO weapon " + " VALUES (%s, %s)"



# df_columns = ["DR_NO", "AREA"]
# data = df[df_columns].to_numpy().tolist()
# db_columns = '("report_dr_no", "area_id")'
# table = 'report_area '
# insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s)"


# print(df.dtypes)
# print(df.iloc[0])
# print(data[0])
# print(insert_query)

# for i in range(2):
#     print(type(data[0][i]))

# cursor.executemany(insert_query, data)

conn.commit()

cursor.close()
conn.close()