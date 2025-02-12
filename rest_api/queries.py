from pymongo import MongoClient
import json

client = MongoClient("mongodb://localhost:27017/")
db = client['nosql_la_crime'] 
reports = db['reports']
upvotes = db['upvotes']

def find_report(report_id):
	report = reports.find_one({'DR_NO': int(report_id)})
	
	return report

def execute_query(query_id):

	pipeline = json.loads(QUERIES[1])


	response = reports.aggregate(pipeline)

	if query_id == 1:
		resp = {}
	elif query_id == 2:
		resp = {}
	elif query_id == 3:
		resp = {}
	elif query_id == 4:
		resp = {}
	elif query_id == 5:
		resp = {}

	return response

QUERIES = {
    1: """
    [
        {
            "$match": {
                "TIME OCC": {
                    "$gte": "0800",
                    "$lte": "1700"
                }
            }
        },
        {
            "$group": {
                "_id": "$Crm Cd",
                "total_reports": {
                    "$sum": 1
                }
            }
        },
        {
            "$project": {
                "Crm Cd": "$_id",
                "total_reports": 1,
                "_id": 0
            }
        },
        {
            "$sort": {
                "total_reports": -1
            }
        }
    ]
    """
}