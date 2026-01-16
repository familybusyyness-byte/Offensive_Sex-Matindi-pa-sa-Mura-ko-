from geopy.geocoders import Nominatim
import time

# Initialize the geolocator (OpenStreetMap)
# user_agent is required to identify your app to the service
geolocator = Nominatim(user_agent="geo_parser_script")

print("--- Reading Location File ---")

try:
    with open('location.txt', 'r') as file:
        # Read all lines from the file
        lines = file.readlines()

    for line in lines:
        # Clean the line and check if it's empty
        line = line.strip()
        if not line:
            continue

        # Split the line "lat,lon" into separate variables
        lat, lon = line.split(',')

        # Convert the coordinates to an address (Reverse Geocoding)
        # We assume the file format is perfectly "lat,lon"
        try:
            location = geolocator.reverse(f"{lat}, {lon}")
            
            print(f"\nCoordinates: {lat}, {lon}")
            print(f"Address:     {location.address}")
            
            # Pause for 1 second to respect OpenStreetMap's usage limits
            time.sleep(1) 
            
        except Exception as e:
            print(f"Could not resolve {lat}, {lon}. Error: {e}")

except FileNotFoundError:
    print("Error: 'location.txt' not found. Run the HTML page first to generate data.")
