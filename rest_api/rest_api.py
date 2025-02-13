from flask import Flask, jsonify
from bson.json_util import dumps
from queries import execute_query, find_report, insert_upvote, insert_report


app = Flask(__name__)


@app.route('/')
def hello_world():
	return 'NoSQL LA Crime REST API'


@app.route('/reports/<report_id>', methods=['GET'])
def get_report(report_id):

	report = find_report(report_id)
	print(report)

	if report:
		return dumps(report), 200
	else:
		return jsonify({'message': 'Report not found'}), 404


@app.route('/query/<query_id>', methods=['GET'])
def run_query(query_id):

	response = execute_query(int(query_id))

	if response:
		return dumps(response), 200
	else:
		return jsonify({'message': 'no response from query'}), 404


@app.route('/upvote', methods=["POST"])
def add_upvote():

	response, message = insert_upvote()

	if response:
		return dumps(response), 200
	else:
		return jsonify({'message': message}), 404


@app.route('/report', methods=["POST"])
def add_report():

	response, message = insert_report()

	if response:
		return dumps(response), 200
	else:
		return jsonify({'message': message}), 404

if __name__ == '__main__':
	app.run(debug=True, host='0.0.0.0', port=5000)
