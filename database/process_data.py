import pandas as pd
import psycopg2
from numpy import nan
import sys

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
    _insert_data_part_2(df[df['Premis Cd'].notna()], 'premise', ['Premis Cd', 'Premis Desc'])
    _insert_data_part_2(df[df['Weapon Used Cd'].notna()], 'weapon', ['Weapon Used Cd', 'Weapon Desc'])
    _insert_data_part_2(df[df['Status'].notna()], 'status', ['Status', 'Status Desc'])

def _insert_data_part_3(dataframe, table, df_columns, db_columns):
    data = dataframe[df_columns].to_numpy().tolist()

    insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def insert_data_part_3(df):
    _insert_data_part_3(df, 'report_area',["DR_NO", "AREA"],'("report_dr_no", "area_id")')
    _insert_data_part_3(df[df['Premis Cd'].notna()], 'report_premise', ["DR_NO", "Premis Cd"], '("report_dr_no", "premise_id")')
    _insert_data_part_3(df[df['Weapon Used Cd'].notna()], 'report_weapon', ["DR_NO", "Weapon Used Cd"], '("report_dr_no", "weapon_id")')
    _insert_data_part_3(df[df['Status'].notna()], 'report_status', ["DR_NO", "Status"], '("report_dr_no", "status_id")')
    _insert_data_part_3(df[df['Rpt Dist No'].notna()], 'report_district', ["DR_NO", "Rpt Dist No"], '("report_dr_no", "district_id")')

def insert_data_part_4_a(df):
    crimes0 = df[['Crm Cd', 'Crm Cd Desc']]
    crimes1 = pd.DataFrame({'Crm Cd': df['Crm Cd 1'], 'Crm Cd Desc': None})
    crimes2 = pd.DataFrame({'Crm Cd': df['Crm Cd 2'], 'Crm Cd Desc': None})
    crimes3 = pd.DataFrame({'Crm Cd': df['Crm Cd 3'], 'Crm Cd Desc': None})
    crimes4 = pd.DataFrame({'Crm Cd': df['Crm Cd 4'], 'Crm Cd Desc': None})
    all_crimes = pd.concat([crimes0, crimes1, crimes2, crimes3, crimes4], ignore_index=True)

    data = all_crimes[all_crimes['Crm Cd'].notna()].drop_duplicates(subset='Crm Cd').values
    insert_query = "INSERT INTO crime" + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def insert_data_part_4_b(df):
    # We assume that 'Crm Cd' is always equal to 'Crm Cd 1'
    crimes1 = pd.DataFrame({'DR_NO': df['DR_NO'], 'Crm Cd': df['Crm Cd 1'], 'category_code': 1 })
    crimes2 = pd.DataFrame({'DR_NO': df['DR_NO'], 'Crm Cd': df['Crm Cd 2'], 'category_code': 2 })
    crimes3 = pd.DataFrame({'DR_NO': df['DR_NO'], 'Crm Cd': df['Crm Cd 3'], 'category_code': 3 })
    crimes4 = pd.DataFrame({'DR_NO': df['DR_NO'], 'Crm Cd': df['Crm Cd 4'], 'category_code': 4 })
    all_crimes = pd.concat([crimes1, crimes2, crimes3, crimes4], ignore_index=True)

    # data = all_crimes[all_crimes['Crm Cd'].notna()].drop_duplicates(subset=['DR_NO', 'Crm Cd']).values
    data = all_crimes[all_crimes['Crm Cd'].notna()].values

    insert_query = "INSERT INTO report_crime" + " VALUES (%s, %s, %s)"
    cursor.executemany(insert_query, data)


def insert_data_part_4(df):
    insert_data_part_4_a(df)
    insert_data_part_4_b(df)

def insert_data_part_5(df):
    df = df[df['Mocodes'].notna()]
    df['Mocodes'] = df['Mocodes'].str.split()
    df = df.explode('Mocodes')
    data = df[['DR_NO', 'Mocodes']].values

    insert_query = "INSERT INTO report_mocode " + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def get_data_file():
    folder_name = "../../data_project_1/"
    file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
    file_path = folder_name + file_name
    file_path_100 = folder_name + "temp_100.csv"
    file_path_10000 = folder_name + "temp_10000.csv"

    files = [file_path, file_path_100, file_path_10000]

    selected_file = file_path_10000

    if (len(sys.argv) > 1):
        selected_file = files[int(sys.argv[1])]

    return selected_file


data_file = get_data_file()
print(data_file)

conn = psycopg2.connect(database="LA_crime_db",
                        host="localhost",
                        user="postgres",
                        password="admin",
                        port="5432")
cursor = conn.cursor()

df = pd.read_csv(data_file, converters={'TIME OCC': str})
# all_columns = ['DR_NO', 'Date Rptd', 'DATE OCC', 'TIME OCC', 'AREA', 'AREA NAME',
#                 'Rpt Dist No', 'Part 1-2', 'Crm Cd', 'Crm Cd Desc', 'Mocodes',
#                 'Vict Age', 'Vict Sex', 'Vict Descent', 'Premis Cd', 'Premis Desc',
#                 'Weapon Used Cd', 'Weapon Desc', 'Status', 'Status Desc', 'Crm Cd 1',
#                 'Crm Cd 2', 'Crm Cd 3', 'Crm Cd 4', 'LOCATION', 'Cross Street', 'LAT',
#                 'LON']

# required pre-processing
df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC'
df = df.replace(float('nan'), None)

# populate table: report
insert_data_part_1(df)

# populate table: area, premise, weapon, status
insert_data_part_2(df)

# populate table: report_area, report_premise, report_weapon, report_status, report_district
insert_data_part_3(df)

# populate table: crime, report_crime
insert_data_part_4(df)

# populate table: report_mocode
insert_data_part_5(df)


conn.commit()

cursor.close()
conn.close()