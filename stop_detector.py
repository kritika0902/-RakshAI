from geopy.distance import geodesic
import time

def calculate_speed(point1, point2, time_seconds):
    """
    Calculates speed in km/h between two GPS points 
    given the time elapsed between them.
    """
    distance_km = geodesic(point1, point2).km
    time_hours = time_seconds / 3600
    
    if time_hours == 0:
        return 0
    
    speed_kmh = distance_km / time_hours
    return round(speed_kmh, 2)


def detect_stop(speed_kmh, stopped_duration_minutes, speed_threshold=5, time_threshold=5):
    """
    Flags a suspicious stop if speed is below threshold 
    for longer than time_threshold minutes.
    """
    if speed_kmh < speed_threshold and stopped_duration_minutes >= time_threshold:
        print(f"🚨 ALERT: Suspicious stop detected! Speed: {speed_kmh} km/h, Stopped for: {stopped_duration_minutes} min")
        return True
    elif speed_kmh < speed_threshold:
        print(f"⚠️  Vehicle slow/stopped. Speed: {speed_kmh} km/h, Duration so far: {stopped_duration_minutes} min (watching...)")
        return False
    else:
        print(f"✅ Normal movement. Speed: {speed_kmh} km/h")
        return False


# --- Test Scenario 1: Normal moving cab ---
print("--- Test 1: Cab moving normally ---")
point_a = (26.4499, 80.3319)
point_b = (26.4520, 80.3350)
speed = calculate_speed(point_a, point_b, time_seconds=60)  # moved in 1 minute
detect_stop(speed, stopped_duration_minutes=1)

# --- Test Scenario 2: Cab stuck in traffic (short stop, not suspicious yet) ---
print("\n--- Test 2: Short stop (traffic signal) ---")
point_c = (26.4545, 80.3380)
point_d = (26.4546, 80.3381)  # barely moved
speed2 = calculate_speed(point_c, point_d, time_seconds=120)
detect_stop(speed2, stopped_duration_minutes=2)

# --- Test Scenario 3: Suspicious long stop in isolated area ---
print("\n--- Test 3: Long suspicious stop ---")
point_e = (26.4700, 80.3600)
point_f = (26.4701, 80.3601)  # barely moved
speed3 = calculate_speed(point_e, point_f, time_seconds=480)  # 8 minutes
detect_stop(speed3, stopped_duration_minutes=8)