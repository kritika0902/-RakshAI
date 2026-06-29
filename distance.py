from geopy.distance import geodesic

def calculate_distance(point1, point2):
    distance = geodesic(point1, point2).km
    return round(distance, 3)

# Test with two real Kanpur locations
psit = (26.4499, 80.3319)        # PSIT Kanpur
kanpur_central = (26.4615, 80.3477)  # Kanpur Central Station

dist = calculate_distance(psit, kanpur_central)
print(f"Distance between PSIT and Kanpur Central: {dist} km")