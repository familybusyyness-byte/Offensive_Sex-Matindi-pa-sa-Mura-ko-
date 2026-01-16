from flask import Flask, request, jsonify
from flask_cors import CORS
from geopy.geocoders import Nominatim
import datetime

app = Flask(__name__)
CORS(app)

# Initialize the Geocoder
geolocator = Nominatim(user_agent="location_tracker_v1")

@app.route('/save_location.php', methods=['POST'])
def handle_location():
    data = request.json
    if not data:
        return jsonify({"status": "error", "message": "No data"}), 400

    lat = data.get('lat')
    lon = data.get('lon')
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Generate the Google Maps Link
    map_link = f"https://www.google.com/maps?q={lat},{lon}"

    print(f"[{timestamp}] Received: {lat}, {lon}")

    try:
        # PARSING: Convert numbers to words
        location_data = geolocator.reverse(f"{lat}, {lon}")
        address = location_data.address if location_data else "Address not found"
        
        # SAVING: Write to location.txt with the Map Link
        with open('location.txt', 'a', encoding='utf-8') as f:
            f.write(f"Timestamp: {timestamp}\n")
            f.write(f"Coordinates: {lat}, {lon}\n")
            f.write(f"Address: {address}\n")
            f.write(f"Google Maps: {map_link}\n") # The clickable link
            f.write("-" * 50 + "\n")

        print(f"Address Found: {address}")
        print(f"Map Link: {map_link}")
        
        return jsonify({"status": "success", "address": address, "map": map_link}), 200

    except Exception as e:
        print(f"Error: {e}")
        with open('location.txt', 'a') as f:
            f.write(f"[{timestamp}] Error during parsing for {lat}, {lon}\n")
            f.write(f"Manual Map Link: {map_link}\n")
            f.write("-" * 50 + "\n")
        return jsonify({"status": "partial_success", "error": str(e)}), 200

if __name__ == '__main__':
    print("------------------------------------------")
    print("Server running! Waiting for HTML button...")
    print("------------------------------------------")
    app.run(port=5001)
