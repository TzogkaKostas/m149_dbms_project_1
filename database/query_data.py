import pandas as pd
import psycopg2


# DROP SCHEMA public CASCADE;
# CREATE SCHEMA public;

conn = psycopg2.connect(database="LA_crime_db",
                        host="localhost",
                        user="postgres",
                        password="admin",
                        port="5432")

cursor = conn.cursor()

query = \
'''
select 
    *
from 
    area;
'''

cursor.execute(query)

res = cursor.fetchall()

print(res)
