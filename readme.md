# Project structure

### Database (database dir)

- `la_crime_db_model.pgerd`
  - ERD schema designed in pgAdmin 4 v8
- `la_crime_db_model.pgerd.png`
  - a png of the ERD schema designed in pgAdmin 4 v8
- `create_la_crime_db.sql`
  - generated script for the creation of postgresql tables
- `process_data.py`
  - file that reads and parses data from the .csv file and inserts it into the database
- `queries.sql`
  - the 13 SQL queries

### Web application (web_application dir)

This directory contains the code for the web application written in Django.


# How to run

### Setup Database

1. Use `./database/create_la_crime_db.sql` file to create the database
2. Use `./database/process_data.py` file to read and parse the data from the .csv file and insert it into the database 

### Start the web application

1. Run `python manage.py runserver` in web_application/LA_crimes directory
2. Open `http://localhost:8000/querying/` in browser

### Use web application

- `http://localhost:8000/querying/`: This is the main page of the website. It contains 2 links to the subpages.
-  `http://localhost:8000/querying/query/`: Querying of data. Here, the use is able to execute one of 13 + 1 queries.
-  `http://localhost:8000/querying/insert_report/`: Insertion of data. Here, the use is able to enter a new reported crime.


# Data cleaning
The following actions were needed in order to handle some inconsistent values in the dataset:

- victic_age: int because there is an entry with 3 characters (120)
- df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC': needed because
crime: concat verically all crime codes and drop duplicates.
- dropping duplicates is needed for keeping only the crime codes that 
        contain a non-empty description.
- crime and mocode: many-to-many relation