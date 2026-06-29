import time
from geopy.distance import geodesic

# A sequence of GPS coordinates simulating a real cab route
# from PSIT Kanpur to Kanpur Central Station
route = [
    (26.4499, 80.3319),  # Start: PSIT Kanpur
    (26.4520, 80.3350),
    (26.4545, 80.3380),
    (26.4570, 80.3410),
    (26.4590, 80.3440),
    (26.4615, 80.3477),  # End: Kanpur Central
]

def simulate_journey(route):
    total_distance = 0
    print("🚖 Journey started...\n")
    
    for i in range(len(route) - 1):
        current_point = route[i]
        next_point = route[i + 1]
        
        # Distance covered in this segment
        segment_distance = geodesic(current_point, next_point).km
        total_distance += segment_distance
        
        print(f"📍 Current location: {current_point}")
        print(f"   Moving to: {next_point}")
        print(f"   Segment distance: {round(segment_distance, 3)} km")
        print(f"   Total distance so far: {round(total_distance, 3)} km\n")
        
        time.sleep(2)  # simulate 2 second delay between GPS updates
    
    print("✅ Journey completed!")
    print(f"Total distance travelled: {round(total_distance, 3)} km")

simulate_journey(route)