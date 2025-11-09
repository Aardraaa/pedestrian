import time
import config
from utils.helpers import simulate_vibrate

class HapticFeedback:
    def __init__(self):
        pass  # No pin

    def vibrate(self, duration=0.5):
        if config.SIMULATE_HAPTIC:
            simulate_vibrate(duration)
        # Else, do nothing or add real haptic if laptop has it