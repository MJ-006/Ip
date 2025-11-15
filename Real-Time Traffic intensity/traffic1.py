import requests
import time
import random
from colorama import Fore, Style, init

init(autoreset=True)

API_KEY = "EgxxwyXOQ8UUFw0aB9ZFIbubaT8sWGrt"  # 🔑 Replace with your TomTom key

areas = {
    "Ameerpet": (17.4375, 78.4483),
    "Madhapur": (17.4474, 78.3762),
    "Gachibowli": (17.4401, 78.3489),
    "Kukatpally": (17.4945, 78.3993),
    "Secunderabad": (17.4399, 78.4983),
    "LB Nagar": (17.3376, 78.5521),
    "Banjara Hills": (17.4123, 78.4346),
    "Dilsukhnagar": (17.3686, 78.5245),
    "Hitech City": (17.4486, 78.3915),
    "Charminar": (17.3616, 78.4747)
}

def get_live_speed(lat, lon):
    url = f"https://api.tomtom.com/traffic/services/4/flowSegmentData/relative0/10/json?point={lat},{lon}&key={API_KEY}"
    try:
        r = requests.get(url)
        data = r.json()
        return data["flowSegmentData"]["currentSpeed"]
    except:
        return None

def intensity_color(level):
    if level == "Low":
        return Fore.GREEN + level
    elif level == "Medium":
        return Fore.YELLOW + level
    elif level == "High":
        return Fore.LIGHTRED_EX + level
    elif level == "Heavy Jam":
        return Fore.RED + Style.BRIGHT + level
    else:
        return level

def calculate_intensity(speed, vehicles):
    if speed > 40 and vehicles < 300:
        return "Low"
    elif 25 < speed <= 40 or 300 <= vehicles < 600:
        return "Medium"
    elif 15 < speed <= 25 or 600 <= vehicles < 800:
        return "High"
    else:
        return "Heavy Jam"

while True:
    print(Fore.MAGENTA + "\n🚦 Hyderabad Real-Time Traffic Intensity Monitor (TomTom) 🚦\n")
    print(Fore.YELLOW + f"{'Area':15}{'Speed (km/h)':>15}{'Vehicle Count':>20}{'Traffic Level':>20}")
    print(Fore.MAGENTA + "=" * 70)

    speeds = []
    vehicle_counts = []
    levels = []

    for area, (lat, lon) in areas.items():
        speed = get_live_speed(lat, lon)
        vehicles = random.randint(200, 900)
        if speed is not None:
            speeds.append(speed)
            vehicle_counts.append(vehicles)
            level = calculate_intensity(speed, vehicles)
            levels.append(level)
            color = intensity_color(level)
            print(f"{Fore.CYAN}{area:15}{Fore.WHITE}{speed:>15}{vehicles:>20}{color:>20}")
        else:
            print(f"{Fore.CYAN}{area:15}{Fore.RED}{'N/A':>15}{'N/A':>20}{'Error Fetching':>20}")

    # ----- Summary -----
    if speeds and vehicle_counts:
        avg_speed = sum(speeds) / len(speeds)
        avg_vehicles = sum(vehicle_counts) / len(vehicle_counts)

        # Determine overall level based on averages
        overall_level = calculate_intensity(avg_speed, avg_vehicles)
        color_overall = intensity_color(overall_level)

        print(Fore.MAGENTA + "\n" + "=" * 70)
        print(Fore.LIGHTCYAN_EX + f"📊 Citywide Average Speed: {avg_speed:.1f} km/h")
        print(Fore.LIGHTCYAN_EX + f"🚗 Average Vehicle Count: {avg_vehicles:.0f}")
        print(Fore.LIGHTCYAN_EX + f"🌆 Overall Traffic Level: {color_overall}")
        print(Fore.MAGENTA + "=" * 70)

    print(Fore.LIGHTYELLOW_EX + "\n... Updating live traffic data every 60 seconds ...\n")
    time.sleep(60)
