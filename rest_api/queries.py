from flask import request
from pymongo import MongoClient
import json

client = MongoClient("mongodb://localhost:27017/")
db = client['nosql_la_crime'] 
reports = db['reports']
upvotes = db['upvotes']

def find_report(report_id):
	report = reports.find_one({'DR_NO': int(report_id)})
	
	return report

def upvote_exists(dr_no, badge_number):
	query = { "DR_NO": dr_no, "badge_number": badge_number}

	response = upvotes.find_one(query)

	return response != None
	

def insert_upvote():

	if not all(key in request.json for key in ["DR_NO", "name", "email", "badge_number"]):
		return None, "error body"

	dr_no = request.json['DR_NO']
	name = request.json['name']
	email = request.json['email']
	badge_number = request.json['badge_number']

	if (upvote_exists(dr_no, badge_number)):
		return None, "already exists"

	upvote = {"DR_NO":dr_no, "name":name, "email":email, "badge_number":badge_number}

	print(upvote)

	response = upvotes.insert_one(upvote)

	return response.inserted_id, ""

def insert_report():

	response = reports.insert_one(request.json)

	return response.inserted_id, ""

def execute_query(query_id):

	if query_id < 1 or query_id > 10:
		return None

	query = QUERIES[query_id]
	print("query ", query_id)

	if query_id == 1:
		start_time = request.args.get('start_time')
		end_time = request.args.get('end_time')

		if not start_time:
			start_time = "0800"
		if not end_time:
			end_time = "2200"

		query = query.replace("__START_TIME__", f'"{start_time}"')
		query = query.replace("__END_TIME__", f'"{end_time}"')

	elif query_id == 2:
		crm_cd = request.args.get('crime_code')
		start_time = request.args.get('start_time')
		end_time = request.args.get('end_time')

		if not crm_cd:
			crm_cd = "354"
		if not start_time:
			start_time = "0800"
		if not end_time:
			end_time = "2200"

		query = query.replace("__CRIME_CODE__", crm_cd)
		query = query.replace("__START_TIME__", f'"{start_time}"')
		query = query.replace("__END_TIME__", f'"{end_time}"')

	elif query_id == 3:
		date_occ = request.args.get('date_occ')
		if not date_occ:
			date_occ = "03/01/2020"

		date_occ += " 12:00:00 AM"

		query = query.replace("__DATE_OCC__", f'"{date_occ}"')

	elif query_id == 4:
		start_time = request.args.get('start_time')
		end_time = request.args.get('end_time')

		if not start_time:
			start_time = "0800"
		if not end_time:
			end_time = "2200"

		query = query.replace("__START_TIME__", f'"{start_time}"')
		query = query.replace("__END_TIME__", f'"{end_time}"')

	elif query_id == 5:
		query = query  # No parameters needed

	elif query_id == 6:
		date_occ = request.args.get('date_occ')
		if not date_occ:
			date_occ = "03/01/2020"

		date_occ += " 12:00:00 AM"

		query = query.replace("__DATE_OCC__", f'"{date_occ}"')

	elif query_id == 10:
		name = request.args.get('name')
		if not name:
			name = "Diana Ewing"

		query = query.replace("__NAME__", f'"{name}"')

	print(query)

	pipeline = json.loads(query.strip())

	if 1 <= query_id <= 5:
		collection = reports
	elif 6 <= query_id <= 10:
		collection = upvotes

	response = collection.aggregate(pipeline)

	return response

QUERIES = {
	1: """
	[
		{
			"$match": {
				"TIME OCC": {
					"$gte": __START_TIME__,
					"$lte": __END_TIME__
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
	""",
	2: """
	[
		{
			"$match": {
				"Crm Cd": __CRIME_CODE__,
				"TIME OCC": {
					"$gte": __START_TIME__,
					"$lte": __END_TIME__
				}
			}
		},
		{
			"$group": {
				"_id": "$Date Rptd",
				"total_reports": { "$sum": 1 }
			}
		},
		{
			"$sort": {
				"_id": 1
			}
		}
	]
	""",

	3: """
	[
		{
			"$match": {
				"DATE OCC": __DATE_OCC__
			}
		},
		{
			"$project": {
				"AREA NAME": 1,
				"Crimes": [
					"$Crm Cd 1",
					"$Crm Cd 2",
					"$Crm Cd 3",
					"$Crm Cd 4"
				]
			}
		},
		{
			"$unwind": "$Crimes"
		},
		{
			"$match": {
				"Crimes": {
					"$ne": null
				}
			}
		},
		{
			"$group": {
				"_id": {
					"AREA NAME": "$AREA NAME",
					"Crime": "$Crimes"
				},
				"count": {
					"$sum": 1
				}
			}
		},
		{
			"$group": {
				"_id": "$_id.AREA NAME",
				"Top Crimes": {
					"$push": {
						"Crime Code": "$_id.Crime",
						"Count": "$count"
					}
				}
			}
		},
		{
			"$project": {
				"Top Crimes": {
					"$slice": ["$Top Crimes", 3]
				}
			}
		}
	]
	""",

	4: """
	[
		{
			"$match": {
				"TIME OCC": {
					"$gte": __START_TIME__,
					"$lte": __END_TIME__
				}
			}
		},
		{
			"$group": {
				"_id": "$Crm Cd",
				"count": { "$sum": 1 }
			}
		},
		{
			"$sort": { "count": 1 }
		},
		{ "$limit": 2 }
	]
	""",

	5: """
	[
		{
			"$match": {
				"Weapon Used Cd": { "$ne": null }
			}
		},
		{
			"$group": {
				"_id": {
					"Crm Cd": "$Crm Cd",
					"Weapon Used Cd": "$Weapon Used Cd"
				},
				"areas": { "$addToSet": "$AREA" }
			}
		},
		{
			"$match": {
				"$expr": { "$gt": [{ "$size": "$areas" }, 1] }
			}
		},
		{
			"$project": {
				"_id": 0,
				"crime_code": "$_id.Crm Cd",
				"weapon_code": "$_id.Weapon Used Cd",
				"areas": 1
			}
		}
	]
	""",

# TODO: ADD THIS LATER. FOR NOW IT FILTERS OUT EVERYTHING
#
# {
#   $match: {
#     "report_details.date_occ":
#       "__DATE_OCC__"
#   }
# },

	6: """
	[
		{
			"$group": {
				"_id": "$DR_NO",
				"upvote_count": { "$sum": 1 }
			}
		},
		{
			"$sort": { "upvote_count": -1 }
		},
		{
			"$limit": 50
		}
	]
	""",

	7: """
	[
		{
			"$group": {
			"_id": "$badge_number",
			"count": { "$sum": 1 }
			}
		},
		{
			"$sort": { "count": -1 }
		},
		{$limit: 50}
	]
	""",

	8: """
	[
		{
			"$lookup": {
				"from": "reports",
				"localField": "DR_NO",
				"foreignField": "DR_NO",
				"as": "report_info"
			}
		},
		{
			"$unwind": "$report_info"
		},
		{
			"$group": {
				"_id": {
					"badge_number": "$badge_number",
					"area_name": "$report_info.AREA NAME"
				}
			}
		},
		{
			"$group": {
				"_id": "$_id.badge_number",
				"total_areas": { "$sum": 1 }
			}
		},
		{
			"$sort": { "total_areas": -1 }
		},
		{
			"$limit": 50
		}
	]
	""",

	9: """
	[
		{
			"$group": {
				"_id": { "DR_NO": "$DR_NO", "email": "$email" }, 
				"distinct_badges": { "$addToSet": "$badge_number" }
			}
		},
		{
			"$match": {
				"$expr": { "$gt": [{ "$size": "$distinct_badges" }, 1] }
			}
		},
		{
			"$project": {
				"_id": 0,
				"DR_NO": "$_id.DR_NO",
				"email": "$_id.email",
				"badge_numbers": "$distinct_badges"
			}
		}
	]
	""",
	10: """
	[
		{
			"$match": {
				"name": __NAME__
			}
		},
		{
			"$lookup": {
				"from": "reports",
				"localField": "DR_NO",
				"foreignField": "DR_NO",
				"as": "report_info"
			}
		},
		{
			"$unwind": "$report_info"
		},
		{
			"$project": {
				"area": "$report_info.AREA NAME",
				"_id": 0
			}
		}
	]
	"""
}