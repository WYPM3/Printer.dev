from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app)

printer_data = []  # In-memory storage for demo

@app.route('/api/printer', methods=['POST'])
def receive_printer_info():
    data = request.get_json()
    if data and 'lan_device' in data:
        filtered = {
            'lan_device': data.get('lan_device')
        }
        printer_data.append(filtered)
        return jsonify({'status': 'success', 'message': 'Printer info received.'}), 201
    return jsonify({'status': 'error', 'message': 'Missing required field: lan_device (IP address).'}), 400

@app.route('/api/printer', methods=['GET'])
def get_printer_info():
    return jsonify(printer_data)

@app.route('/')
def serve_index():
    return send_from_directory(os.path.dirname(__file__), 'index.html')

if __name__ == '__main__':
    app.run(debug=True)










