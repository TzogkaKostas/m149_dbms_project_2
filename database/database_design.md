# Database design

## Collections

### Reports
Since we are implementing a NoSQL database there is no need to normalize the database schema. Therefore, the database schema has the same format as the .csv files which contains the data. More specifically, LA-CRIME data is read from the .csv file using pandas, converted into a dictionary (json format) and directly inserted into the database. 
Here someone could notice the benefit of having an NoSQL database in comparison to a relational database in which much more effort was needed in order to design the database and process and insert the data into it. 

### Upvotes
Faker library was used in order to generate random ids, names and emails. During generation of upvotes the following were ensured:
1) Badge numbers were unique per officer
2) At least 1/3 of the reports had at least one upvote
3) Each police officer did not have more than 1000 upvotes
4) Some officers would have the same email. This was need so that query 9 had non-empty result


## Indices
Based on the project requirements, indexes were created on fields:
1) reports. `DR_NO`. This field uniquely identifies a report, so having a index on this field greatly improve the performance of queries which use operator $group or $lookup on this field.
2) reports. `Crm Cd`. There are many queries which use operator $group on `Crm Cd` field.
3) reports. `TIME OCC`. This fields is frequently used in _range_ queries which means that a b+tree can greatly improve the performance.
4) upvotes. `DR_NO`. There are many queries which use operator $group and $lookup on `DR_NO` field.
5) upvotes. `badge_number`. There are many queries which use operator $group and $lookup on `badge_number` field.
   
