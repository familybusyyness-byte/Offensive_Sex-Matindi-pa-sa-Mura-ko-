from geopy.geocoders import Nominatim

geolocator = Nominatim(user_agent="my_request")

try:
    with open('location.txt', 'r') as f:
        for line in f:
            coords = line.strip()
            location = geolocator.reverse(coords)
            print(f"Coordinates Found: {coords}")
            print(f"Address in Words: {location.address}\n")
except FileNotFoundError:
    print("location.txt not found yet. Make sure to click the button in HTML first!")
