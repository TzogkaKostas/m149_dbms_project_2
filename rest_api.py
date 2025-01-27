from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson.json_util import dumps

app = Flask(__name__)

client = MongoClient("mongodb://localhost:27017/")
db = client['nosql_la_crime'] 
reports = db['reports']


@app.route('/')
def hello_world():
    return 'NoSQL LA Crime REST API'


@app.route('/reports/<report_id>', methods=['GET'])
def get_report(report_id):
    report = reports.find_one({'DR_NO': int(report_id)})

    print(report)

    if report:
        return dumps(report), 200
    else:
        return jsonify({'message': 'Report not found'}), 404


@app.route('/query/<query_id>', methods=['GET'])
def get_report(query_id):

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

    # if report:
        # return dumps(report), 200
    # else:
        # return jsonify({'message': 'Report not found'}), 404


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
