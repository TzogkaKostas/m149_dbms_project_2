import sys
import time
import pymongo
import pandas as pd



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


def get_data():
  data =[
  	  { "dr_no": "12345678", "victim_age": 18 },
  	  { "dr_no": "12345679", "victim_age": 28 }
  ] 

  return data

start = time.time()


data_file = get_data_file()
print(data_file)


df = pd.read_csv(data_file, converters={'TIME OCC': str})
# all_columns = ['DR_NO', 'Date Rptd', 'DATE OCC', 'TIME OCC', 'AREA', 'AREA NAME',
#                 'Rpt Dist No', 'Part 1-2', 'Crm Cd', 'Crm Cd Desc', 'Mocodes',
#                 'Vict Age', 'Vict Sex', 'Vict Descent', 'Premis Cd', 'Premis Desc',
#                 'Weapon Used Cd', 'Weapon Desc', 'Status', 'Status Desc', 'Crm Cd 1',
#                 'Crm Cd 2', 'Crm Cd 3', 'Crm Cd 4', 'LOCATION', 'Cross Street', 'LAT',
#                 'LON']

# required pre-processing
df.loc[df['Status Desc'] == 'UNK', ['Status']] = 'CC'
df = df.replace(float('nan'), None)

json_records = df.to_dict(orient="records")

db_client = pymongo.MongoClient("mongodb://localhost:27017/")
nosql_la_crime = db_client["nosql_la_crime"]
reports_collection = nosql_la_crime["reports"]

reports_collection.create_index('DR_NO', unique = True)
reports_collection.create_index('Crm Cd', unique = False)

x = reports_collection.insert_many(json_records)
print(reports_collection.count_documents({}))


end = time.time()
print('Elapsed Time:', (end - start)/60)