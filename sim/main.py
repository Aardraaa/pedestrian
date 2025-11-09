import time
import threading
from object_detection.yolo_detector import YOLODetector
from distance_estimation.distance_estimator import DistanceEstimator
from feedback.voice_feedback import VoiceFeedback
from feedback.haptic_feedback import HapticFeedback
from navigation.graphhopper_nav import GraphHopperNav
from gps.gps_readers import GPSReader
from utils.helpers import threaded, cleanup
import config

@threaded
def object_detection_loop(detector, voice, haptic):
    while True:
        detections = detector.detect_objects()
        for det in detections:
            if det['class'] in ['person', 'car', 'obstacle']:
                voice.speak(f"Obstacle detected: {det['class']}")
                haptic.vibrate()
        time.sleep(0.05)  # Faster for low latency (~20 FPS)

@threaded
def distance_loop(estimator, voice, haptic):
    while True:
        dist = estimator.get_distance()
        if dist < config.OBSTACLE_THRESHOLD:
            voice.speak(f"Obstacle {dist:.1f} meters ahead")
            haptic.vibrate(1.0)
        time.sleep(0.1)  # Balanced for responsiveness

@threaded
def navigation_loop(nav, voice, gps):
    while True:
        start_lat, start_lon = gps.get_position()
        if start_lat and start_lon:
            end_lat, end_lon = 37.7849, -122.4094  # Dynamic input via voice or UI
            route = nav.get_route(start_lat, start_lon, end_lat, end_lon)
            if route:
                instructions = route['paths'][0]['instructions']
                for instr in instructions:
                    voice.speak(instr['text'])
                    time.sleep(2)  # Faster guidance
        time.sleep(5)  # Recalculate less frequently for efficiency

def main():
    detector = YOLODetector()
    estimator = DistanceEstimator()
    voice = VoiceFeedback()
    haptic = HapticFeedback()
    nav = GraphHopperNav()
    gps = GPSReader()

    # Start threads
    object_detection_loop(detector, voice, haptic)
    distance_loop(estimator, voice, haptic)
    navigation_loop(nav, voice, gps)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        detector.close()
        gps.close()
        cleanup()

if __name__ == '__main__':
    main()