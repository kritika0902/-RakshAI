from geopy.distance import geodesic

def distance_from_line(point, start, end):
    """
    Estimates how far 'point' is from the straight line between start and end.
    Uses a simple approximation: minimum distance to start or end,
    compared against the direct start-end distance.
    """
    dist_to_start = geodesic(point, start).km
    dist_to_end = geodesic(point, end).km
    direct_distance = geodesic(start, end).km
    
    # If point is roughly "between" start and end, this estimates 
    # perpendicular distance using triangle geometry
    if direct_distance == 0:
        return dist_to_start
    
    # Simple deviation estimate: how much extra distance vs direct path
    deviation = (dist_to_start + dist_to_end) - direct_distance
    return round(deviation, 3)


def check_deviation(current_point, start, end, threshold_km=0.5):
    deviation = distance_from_line(current_point, start, end)
    
    if deviation > threshold_km:
        print(f"🚨 ALERT: Route deviation detected! Deviation: {deviation} km (threshold: {threshold_km} km)")
        return True
    else:
        print(f"✅ On route. Deviation: {deviation} km (within {threshold_km} km threshold)")
        return False


# Test scenario
start = (26.4499, 80.3319)   # PSIT Kanpur
end = (26.4615, 80.3477)     # Kanpur Central

print("--- Test 1: Normal point on route ---")
normal_point = (26.4545, 80.3380)
check_deviation(normal_point, start, end)

print("\n--- Test 2: Deviated point (cab went off route) ---")
deviated_point = (26.4700, 80.3600)  # Far off path - simulating wrong turn
check_deviation(deviated_point, start, end)