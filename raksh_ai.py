import time
from datetime import datetime
from geopy.distance import geodesic
import os
from dotenv import load_dotenv
from twilio.rest import Client

# ============ SETUP ============
load_dotenv()

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_whatsapp = os.getenv("TWILIO_WHATSAPP_NUMBER")
my_whatsapp = os.getenv("MY_WHATSAPP_NUMBER")

client = Client(account_sid, auth_token)

alert_already_sent = False  # ensures we only alert once per journey


# ============ CORE FUNCTIONS ============

def calculate_deviation(point, start, end):
    dist_to_start = geodesic(point, start).km
    dist_to_end = geodesic(point, end).km
    direct_distance = geodesic(start, end).km
    if direct_distance == 0:
        return dist_to_start
    return round((dist_to_start + dist_to_end) - direct_distance, 3)


def calculate_speed(point1, point2, time_seconds):
    distance_km = geodesic(point1, point2).km
    time_hours = time_seconds / 3600
    if time_hours == 0:
        return 0
    return round(distance_km / time_hours, 2)


def calculate_safety_score(deviation_km, stopped_duration_minutes, speed_kmh, current_hour):
    score = 0
    reasons = []

    if deviation_km > 0.5:
        score += 30
        reasons.append(f"Route deviation of {deviation_km} km")

    if speed_kmh < 5 and stopped_duration_minutes >= 5:
        score += 25
        reasons.append(f"Stopped for {stopped_duration_minutes} min at low speed")

    is_night = current_hour >= 21 or current_hour < 5
    if is_night:
        score += 15
        reasons.append("Night time travel")

    if is_night and speed_kmh < 5 and stopped_duration_minutes >= 5:
        score += 25
        reasons.append("Night + isolated stop combo")

    return min(score, 100), reasons


def send_whatsapp_alert(location, safety_score, reasons):
    reasons_text = ", ".join(reasons) if reasons else "Multiple risk factors"
    message_body = (
        f"🚨 RakshAI ALERT 🚨\n"
        f"Unusual journey activity detected.\n"
        f"Safety Score: {safety_score}/100\n"
        f"Reasons: {reasons_text}\n"
        f"Last location: {location}\n"
        f"Google Maps: https://maps.google.com/?q={location[0]},{location[1]}"
    )
    message = client.messages.create(body=message_body, from_=twilio_whatsapp, to=my_whatsapp)
    print(f"📲 WhatsApp alert sent! SID: {message.sid}")


# ============ MAIN PIPELINE ============

def run_journey(route, stop_durations, current_hour, time_between_points=60, alert_threshold=60):
    """
    route: list of (lat, lon) tuples representing the journey
    stop_durations: list of how many minutes 'stopped' at each point (0 if moving normally)
    current_hour: hour of day (0-23) for night-time risk calculation
    """
    global alert_already_sent
    start = route[0]
    end = route[-1]

    print(f"🚖 Journey started at hour {current_hour}:00\n")

    for i in range(len(route) - 1):
        current_point = route[i]
        next_point = route[i + 1]
        stopped_minutes = stop_durations[i]

        deviation = calculate_deviation(current_point, start, end)
        if stopped_minutes > 0:
            # If marked as "stopped", speed should reflect that — near zero
            speed = round(0.05 + (stopped_minutes * 0.01), 2)  # simulates near-stationary speed
        else:
            speed = calculate_speed(current_point, next_point, time_between_points)
        score, reasons = calculate_safety_score(deviation, stopped_minutes, speed, current_hour)

        print(f"📍 Location: {current_point}")
        print(f"   Deviation: {deviation} km | Speed: {speed} km/h | Stopped: {stopped_minutes} min")
        print(f"   📊 Safety Score: {score}/100")

        if reasons:
            for r in reasons:
                print(f"     ⚠️  {r}")

        if score >= alert_threshold and not alert_already_sent:
            print(f"   🚨🚨 THRESHOLD CROSSED! Sending alert...")
            send_whatsapp_alert(current_point, score, reasons)
            alert_already_sent = True
        else:
            print(f"   ✅ Below threshold ({alert_threshold}). Continuing journey.\n")

        time.sleep(1)  # simulate real-time delay (shortened for testing)

    print("\n✅ Journey simulation complete.")


# ============ TEST SCENARIO ============

if __name__ == "__main__":

    # ===== SCENARIO 1: Completely safe daytime journey =====
    print("=" * 50)
    print("SCENARIO 1: Safe daytime journey (no risk expected)")
    print("=" * 50)
    alert_already_sent = False
    safe_day_route = [
        (26.4499, 80.3319),
        (26.4520, 80.3350),
        (26.4545, 80.3380),
        (26.4570, 80.3410),
        (26.4615, 80.3477),
    ]
    safe_day_stops = [0, 0, 0, 0, 0]
    run_journey(safe_day_route, safe_day_stops, current_hour=14)  # 2 PM


    # ===== SCENARIO 2: Safe night journey (just late, nothing wrong) =====
    print("\n" + "=" * 50)
    print("SCENARIO 2: Late night journey, but moving normally (no risk expected)")
    print("=" * 50)
    alert_already_sent = False
    safe_night_route = [
        (26.4499, 80.3319),
        (26.4520, 80.3350),
        (26.4545, 80.3380),
        (26.4570, 80.3410),
        (26.4615, 80.3477),
    ]
    safe_night_stops = [0, 0, 0, 0, 0]
    run_journey(safe_night_route, safe_night_stops, current_hour=22)  # 10 PM


    # ===== SCENARIO 3: Short traffic-signal stop, daytime (no risk expected) =====
    print("\n" + "=" * 50)
    print("SCENARIO 3: Brief traffic stop, daytime (no risk expected)")
    print("=" * 50)
    alert_already_sent = False
    traffic_route = [
        (26.4499, 80.3319),
        (26.4520, 80.3350),
        (26.4545, 80.3380),
        (26.4570, 80.3410),
        (26.4615, 80.3477),
    ]
    traffic_stops = [0, 0, 2, 0, 0]  # just a 2-minute signal stop
    run_journey(traffic_route, traffic_stops, current_hour=14)


    # ===== SCENARIO 4: THE REAL DANGER (deviation + stop + night) =====
    print("\n" + "=" * 50)
    print("SCENARIO 4: Dangerous journey - deviation + isolated stop + night")
    print("=" * 50)
    alert_already_sent = False
    danger_route = [
        (26.4499, 80.3319),
        (26.4545, 80.3380),
        (26.4700, 80.3600),
        (26.4701, 80.3601),
        (26.4615, 80.3477),
    ]
    danger_stops = [0, 0, 0, 8, 0]
    run_journey(danger_route, danger_stops, current_hour=23)