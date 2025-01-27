import pymongo

client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client['nosql_la_crime'] 
reports = db['reports']

start_time = "0800"
end_time = "0900"

pipeline = [
	{"$match": {"TIME OCC": {"$gte": start_time, "$lte": end_time}}},
	{"$group": {"_id": "$Crm Cd", "total_reports": {"$sum": 1}}},
	{"$project": {"Crm Cd": "$_id", "total_reports": 1, "_id": 0}},
	{"$sort": {"total_reports": -1}}  # Sort by the total reports in descending order
]

results = reports.aggregate(pipeline)

# print(results.to_list())

for record in results:
	print(record['TIME OCC'])
	# print(f"Time: {record['_id']}, Total Reports: {record['total_reports']}")