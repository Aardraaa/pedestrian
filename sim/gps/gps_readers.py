import time
import config

class GPSReader:
    def __init__(self):
        self.current_lat = config.MOCK_LAT
        self.current_lon = config.MOCK_LON

    def read_gps(self):
        # Simulate GPS update
        time.sleep(0.5)
        return self.current_lat, self.current_lon

    def get_position(self):
        return self.current_lat, self.current_lon

    def close(self):
        pass  # No serial to close