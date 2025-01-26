import sys
from faker import Faker
import random
import pandas as pd
import pymongo



def get_data_file():
	folder_name = "../data_project_1/"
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

    report_ids = df['DR_NO'].dropna().values

    return report_ids


def generate_officers(fake, num_officers):
    used_badge_numbers = set()
    officers = {}

    while len(used_badge_numbers) < num_officers:
        badge_number = fake.random_int(min=1000, max=9999)
        if badge_number not in used_badge_numbers:
            used_badge_numbers.add(badge_number)
            officers[badge_number] = {
                'name': fake.name(),
                'email': fake.email(),
                'badge_number': badge_number,
                'total_upvotes': 0
            }

    return officers


def get_random_officer(officers, max_upvotes):
    officers_list = list(officers.values())

    officer = random.choice(officers_list)
    while officer['total_upvotes'] >= max_upvotes:
        officer = random.choice(officers_list)
    return officer


def generate_upvotes(report_ids, officers, upvote_threshold=1/3, max_upvotes=1000):
    upvotes = []

    upvoted_reports = random.sample(report_ids.tolist(), int(len(report_ids) * upvote_threshold))

    for report_id in upvoted_reports:
        officer = get_random_officer(officers, max_upvotes)

        officer['total_upvotes'] += 1

        upvotes.append({
            'DR_NO': report_id,
            'name': officer['name'],
            'email': officer['email'],
            'badge_number': officer['badge_number']
        })

    return upvotes

def insert_data(data):
    db_client = pymongo.MongoClient("mongodb://localhost:27017/")
    nosql_la_crime = db_client["nosql_la_crime"]

    report_collection = nosql_la_crime["upvotes"]

    report_collection.insert_many(data)


def main():
    fake = Faker()

    data_file = get_data_file()

    report_ids = read_data(data_file)

    num_officers = 300

    officer_lookup = generate_officers(fake, num_officers)

    upvotes = generate_upvotes(report_ids, officer_lookup)

    # for upvote in upvotes:
        # print(upvote)
    
    insert_data(upvotes)



if __name__ == "__main__":
    main()
