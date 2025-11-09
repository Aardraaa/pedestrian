import time
import config
from utils.helpers import simulate_distance

class DistanceEstimator:
    def __init__(self):
        pass  # No hardware

    def get_distance(self):
        if config.SIMULATE_DISTANCE:
            return simulate_distance()  # Keyboard/random simulation
        # Optional: Add monocular depth estimation using OpenCV (requires calibration)
        # For now, simulate
        return simulate_distance()