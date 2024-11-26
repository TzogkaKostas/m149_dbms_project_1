victic_age: int because there is an entry with 3 characters (120)
df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC': needed because
crime: concat verically all crime codes and drop duplicates.
        dropping duplicates is needed for keeping only the crime codes that 
        contain a non-empty description.
crime and mocode: many-to-many relation








# Project structure

## Database

- **la_crime_db_model.pgerd**
  - ERD schema designed in pgAdmin 4 v8
- **la_crime_db_model.pgerd.png**
  - a png of the ERD schema designed in pgAdmin 4 v8
- **create_la_crime_db.sql**
  - generated script for the creation of postgresql tables
- **process_data.py**
  - file that reads and parses data from the .csv file and inserts them into the database
- **queries.sql**
  - the 13 SQL queries

## Web application

This directory contains the code for the web application written in Django.

