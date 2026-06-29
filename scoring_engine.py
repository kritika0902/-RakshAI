from datetime import datetime

def calculate_safety_score(deviation_km, stopped_duration_minutes, speed_kmh, current_hour):
    """
    Combines multiple risk signals into a single safety score (0-100).
    Higher score = higher risk.
    """
    score = 0
    reasons = []
    
    # Signal 1: Route deviation
    if deviation_km > 0.5:
        score += 30
        reasons.append(f"Route deviation of {deviation_km} km (+30)")
    
    # Signal 2: Suspicious stop
    if speed_kmh < 5 and stopped_duration_minutes >= 5:
        score += 25
        reasons.append(f"Stopped for {stopped_duration_minutes} min at low speed (+25)")
    
    # Signal 3: Night time travel (9 PM - 5 AM considered higher risk)
    is_night = current_hour >= 21 or current_hour < 5
    if is_night:
        score += 15
        reasons.append("Night time travel (+15)")
    
    # Signal 4: Night + stopped combo (extra risk - compounding factor)
    if is_night and speed_kmh < 5 and stopped_duration_minutes >= 5:
        score += 25
        reasons.append("Night + isolated stop combo (+25)")
    
    return min(score, 100), reasons


def evaluate_journey(deviation_km, stopped_duration_minutes, speed_kmh, current_hour, alert_threshold=60):
    score, reasons = calculate_safety_score(deviation_km, stopped_duration_minutes, speed_kmh, current_hour)
    
    print(f"📊 Safety Score: {score}/100")
    if reasons:
        print("   Risk factors detected:")
        for r in reasons:
            print(f"     - {r}")
    else:
        print("   No risk factors detected.")
    
    if score >= alert_threshold:
        print(f"🚨🚨 CRITICAL ALERT: Score {score} crossed threshold {alert_threshold}. Sending SMS alert!\n")
        return True
    else:
        print(f"✅ Score {score} below threshold {alert_threshold}. No alert needed.\n")
        return False


# --- Test Scenario 1: Completely normal daytime journey ---
print("=== Test 1: Normal daytime journey ===")
evaluate_journey(deviation_km=0.1, stopped_duration_minutes=1, speed_kmh=25, current_hour=14)

# --- Test Scenario 2: Minor deviation only, daytime ---
print("=== Test 2: Slight deviation, daytime (probably fine) ===")
evaluate_journey(deviation_km=0.7, stopped_duration_minutes=1, speed_kmh=20, current_hour=15)

# --- Test Scenario 3: Night journey, normal movement ---
print("=== Test 3: Night journey, but moving normally ===")
evaluate_journey(deviation_km=0.1, stopped_duration_minutes=1, speed_kmh=22, current_hour=23)

# --- Test Scenario 4: THE DANGEROUS CASE - deviation + stop + night ---
print("=== Test 4: Deviation + suspicious stop + night time (real danger scenario) ===")
evaluate_journey(deviation_km=1.2, stopped_duration_minutes=8, speed_kmh=0.5, current_hour=23)
