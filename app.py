from flask import Flask, render_template, request
from geopy.distance import geodesic
import os
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

app = Flask(__name__)

account_sid = os.getenv("TWILIO_ACCOUNT_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
twilio_whatsapp = os.getenv("TWILIO_WHATSAPP_NUMBER")
my_whatsapp = os.getenv("MY_WHATSAPP_NUMBER")

client = Client(account_sid, auth_token)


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
    return message.sid


@app.route("/")
def home():
    return render_template("index.html", results=None)


@app.route("/start_journey", methods=["POST"])
def start_journey():
    route = [
        (26.4499, 80.3319),
        (26.4545, 80.3380),
        (26.4700, 80.3600),
        (26.4701, 80.3601),
        (26.4615, 80.3477),
    ]
    stop_durations = [0, 0, 0, 8, 0]
    current_hour = 23
    time_between_points = 60

    start = route[0]
    end = route[-1]
    alert_sent_flag = False
    results = []

    for i in range(len(route) - 1):
        current_point = route[i]
        next_point = route[i + 1]
        stopped_minutes = stop_durations[i]

        deviation = calculate_deviation(current_point, start, end)

        if stopped_minutes > 0:
            speed = round(0.05 + (stopped_minutes * 0.01), 2)
        else:
            speed = calculate_speed(current_point, next_point, time_between_points)

        score, reasons = calculate_safety_score(deviation, stopped_minutes, speed, current_hour)

        alert_sent_this_point = False
        if score >= 60 and not alert_sent_flag:
            send_whatsapp_alert(current_point, score, reasons)
            alert_sent_flag = True
            alert_sent_this_point = True

        results.append({
            "location": current_point,
            "deviation": deviation,
            "speed": speed,
            "stopped": stopped_minutes,
            "score": score,
            "reasons": reasons,
            "alert_sent": alert_sent_this_point
        })

    return render_template("index.html", results=results)


if __name__ == "__main__":
    app.run(debug=True)