import sys
from faker import Faker
import random
import pandas as pd
import pymongo
import time
import numpy as np


def get_data_file():
	folder_name = "../../data_project_1/"
	file_path = folder_name + "Crime_Data_from_2020_to_Present_20241027.csv"
	file_path_100 = folder_name + "temp_100.csv"
	file_path_10000 = folder_name + "temp_10000.csv"

	files = [file_path, file_path_100, file_path_10000]

	selected_file = file_path_10000

	if (len(sys.argv) > 1):
		selected_file = files[int(sys.argv[1])]

	return selected_file


def read_data(file_path):
	print(f"Loading data from: {file_path}")

	df = pd.read_csv(file_path, converters={'TIME OCC': str})

	# Replace "UNK" in 'Status Desc' with 'CC' in 'Status' column
	df.loc[df['Status Desc'] == 'UNK', 'Status'] = 'CC'

	report_DR_NOs = df['DR_NO'].dropna().values

	return report_DR_NOs.tolist()


def generate_officers(fake, num_officers):
	used_badge_numbers = set()
	officers = {}

	# allow some duplicate emails so that query 9 has non-empty results
	emails = [fake.email() for _ in range(int(0.95*num_officers))]

	while len(used_badge_numbers) < num_officers:
		badge_number = fake.random_int(min=1000, max=9999)
		if badge_number not in used_badge_numbers:
			used_badge_numbers.add(badge_number)

			officers[badge_number] = {
				'name': fake.name(),
				'email': random.choice(emails),
				'badge_number': badge_number,
				'total_upvotes': 0
			}

	return officers


def get_random_officer(officers, max_upvotes):

	if len(officers) == 0:
		return None

	officer = random.choice(list(officers.values()))
	while officer['total_upvotes'] >= max_upvotes:
		officers.pop(officer['badge_number'])
		if len(officers) == 0:
			return None
		
		officer = random.choice(list(officers.values()))

	return officer


def generate_upvotes(report_DR_NOs, officers, upvote_threshold=1/3, max_upvotes_per_officer=1000):
	upvotes = []
	upvoted_reports = random.choices(report_DR_NOs, k=int(len(report_DR_NOs) * upvote_threshold))

	for dr_no in upvoted_reports:
		officer = get_random_officer(officers, max_upvotes_per_officer)
		if not officer:
			break

		officer['total_upvotes'] += 1

		upvotes.append({
			'DR_NO': dr_no,
			'name': officer['name'],
			'email': officer['email'],
			'badge_number': officer['badge_number']
		})

	return upvotes

def insert_data(data):
	db_client = pymongo.MongoClient("mongodb://localhost:27017/")
	nosql_la_crime = db_client["nosql_la_crime"]

	upvotes_collection = nosql_la_crime["upvotes"]

	upvotes_collection.create_index('DR_NO', unique = False)
	upvotes_collection.create_index('badge_number', unique = False)

	upvotes_collection.insert_many(data)

	print(upvotes_collection.count_documents({}), "upvotes inserted into 'upvotes' collection")


start = time.time()

fake = Faker()

data_file = get_data_file()
report_DR_NOs = read_data(data_file)

officers = generate_officers(fake, 300)

upvotes = generate_upvotes(report_DR_NOs, officers)

insert_data(upvotes)

end = time.time()
print('Elapsed Time:', (end - start))