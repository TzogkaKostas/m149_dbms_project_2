# Project structure

### Database (database dir)

- `insert_reports.py`
  - file that creates the collections/indexes and reads and parses data from the .csv file and inserts it into the database. Indexes were created for fields 'DR_NO', 'Crm Cd' and 'badge_number' which are mostly used during the $group stage of aggregation pipeline of the queries.
- `insert_upvotes.py`
  - file that generates upvotes and inserts them into the database
- `mongodb_queries.json`
  - the 10 queries. These can be used directly in MongoDB.

### REST API (rest_api dir)

This directory contains the code for the REST API written in Flask.


# How to run

### Setup Database

1. Use `./database/insert_reports.py` file to create the collections/indexes in the database and read/parse the data from the .csv file and insert it into the database
2. Use `./database/insert_upvotes.py` file to generate the upvotes and insert them into the database
  

### Start the REST API

1. Run `python3 rest_api.py` in rest_api directory
2. Use `http://127.0.0.1:5000/` URL in the REST API client. E.g Postman

### Use REST API

- `http://localhost:8000/query/<query id>?param1=value1&param2=value2...`: Querying of data. One of the 10 queries are expected here. Parameters (start_time, end_time etc) are optional.
- `http://localhost:8000/upvote/`: Insertion of an upvote. A POST request which contains DR_NO, name, email and badge_number as field names in the request body is expected.
- `http://localhost:8000/report/`: Insertion of a report. A POST request which contains the fields that are described in the project description (DR_NO, Date Rptd, DATE OCC etc) is expected here.