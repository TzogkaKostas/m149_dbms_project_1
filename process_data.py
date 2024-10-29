import pandas as pd
import psycopg2

def insert_data(df, table, df_columns, db_columns=None):
    data = df[df_columns].drop_duplicates().values
    if db_columns:
        insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s)"
    else:
        insert_query = "INSERT INTO " + table + " VALUES (%s, %s)"

    cursor.executemany(insert_query, data)

def insert_data_part_2():
    insert_data(df, 'area', ['AREA', 'AREA NAME'])
    ## crime
    insert_data(df, 'premise', ['Premis Cd', 'Premis Desc'])
    insert_data(df, ['Weapon Used Cd', 'Weapon Desc'])
    ## mocode
    insert_data(df, ['Status', 'Status Desc'])
    ## district

file_name = "Crime_Data_from_2020_to_Present_20241027.csv"
file_path = "../data_project_1/" + file_name
file_path = "./temp.csv"

df = pd.read_csv(file_path, converters={'TIME OCC': str})

conn = psycopg2.connect(database="LA_crime_db",
                        host="localhost",
                        user="postgres",
                        password="admin",
                        port="5432")
cursor = conn.cursor()


print(df.columns)

# insert_data(df, 'area', ['AREA', 'AREA NAME'])

# all_columns = ['DR_NO', 'Date Rptd', 'DATE OCC', 'TIME OCC', 'AREA', 'AREA NAME',
#                 'Rpt Dist No', 'Part 1-2', 'Crm Cd', 'Crm Cd Desc', 'Mocodes',
#                 'Vict Age', 'Vict Sex', 'Vict Descent', 'Premis Cd', 'Premis Desc',
#                 'Weapon Used Cd', 'Weapon Desc', 'Status', 'Status Desc', 'Crm Cd 1',
#                 'Crm Cd 2', 'Crm Cd 3', 'Crm Cd 4', 'LOCATION', 'Cross Street', 'LAT',
#                 'LON']

df = df.replace(float('nan'), None)
df_columns = ["DR_NO", "Date Rptd", "DATE OCC", "TIME OCC", "Vict Age", "Vict Sex", "Vict Descent", "LOCATION", "Cross Street", "LAT", "LON"]
data = df[df_columns].values
db_columns = '("DR_NO", "date_rptd", "date_occ", "time_occ", "age", "sex", "descent", "location", "cross_street", "latitude", "longitude")'
table = 'report'

print(df)
print(data[0])

for i in range(11):
    print(type(data[0][i]))


cursor.execute("SET datestyle = 'MDY';")

insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
# insert_query = "INSERT INTO " + table + db_columns + " VALUES (%s, %s, %s, '%s', %s, %s, %s, %s, %s, %s, %s)"

print(insert_query)

cursor.executemany(insert_query, data)

conn.commit()

cursor.close()
conn.close()