import requests
import config

class OSMClient:
    def __init__(self):
        self.base_url = 'https://api.openstreetmap.org/api/0.6'

    def get_map_data(self, bbox):
        # Fetch OSM data for a bounding box (simplified)
        # bbox should be a string like "min_lon,min_lat,max_lon,max_lat"
        try:
            response = requests.get(f'{self.base_url}/map?bbox={bbox}', timeout=5)  # 5s timeout for low latency
            if response.status_code == 200:
                return response.json()
            else:
                print(f"OSM API Error: {response.status_code} - {response.text}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"OSM Client Error: {e}")
            return None