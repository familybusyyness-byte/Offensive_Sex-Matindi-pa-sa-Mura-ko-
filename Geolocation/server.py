from flask import Flask, request, jsonify
from flask_cors import CORS # You may need to run: pip install flask-cors

app = Flask(__name__)
CORS(app) # This allows your browser to talk to the script

@app.route('/save_location.php', methods=['POST'])
def save_data():
    data = request.json
    if data:
        lat = data.get('lat')
        lon = data.get('lon')
        # This creates the file on your desktop
        with open('location.txt', 'a') as f:
            f.write(f"{lat},{lon}\n")
        print(f"Received: {lat}, {lon}")
        return "Success", 200
    return "No data", 400

if __name__ == '__main__':
    print("Server starting... Keep this window open!")
    app.run(port=5000)
