# Project structure

### Database (database dir)

- `la_crime_db_model.pgerd`
  - ERD schema designed in pgAdmin 4 v8
- `la_crime_db_model.pgerd.png`
  - a png of the ERD schema designed in pgAdmin 4 v8
- `create_la_crime_db.sql`
  - generated script for the creation of postgresql tables
- `create_indices_la_crime_db.sql`
  - script for the creation of indices
- `database_design.md`
  - a file which describes how the database was designed and how it was populated with data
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
3. Use `./database/create_indices_la_crime_db.sql` file to create the indices
  

### Start the web application

1. Run `python manage.py runserver` in web_application/LA_crimes directory
2. Open `http://localhost:8000/querying/` in browser

### Use web application

- `http://localhost:8000/querying/`: This is the main page of the website. It contains 2 links to the subpages.
-  `http://localhost:8000/querying/query/`: Querying of data. Here, the user is able to execute one of 13 + 1 queries.
-  `http://localhost:8000/querying/insert_report/`: Insertion of data. Here, the user is able to enter a new reported crime.
