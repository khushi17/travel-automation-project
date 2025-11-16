import matplotlib.pyplot as plt
from storage import Storage
import pandas as pd

class AnalyticsAgent:
    def __init__(self):
        self.storage = Storage()

    def generate_dashboard(self):
        data = self.storage.load_itineraries()
        if not data:
            print("No itineraries found. Run planner first.")
            return None

        df = pd.DataFrame([
            {
                "employee": d["employee"],
                "destination": d["destination"],
                "flight_cost": d["flight"]["price"],
                "hotel_cost": d["hotel"]["price_per_night"]
            }
            for d in data
        ])

        df["total_cost"] = df["flight_cost"] + df["hotel_cost"]

        # Create chart
        plt.figure(figsize=(10, 5))
        plt.bar(df["employee"], df["total_cost"])
        plt.title("Total Travel Cost per Employee")
        plt.xlabel("Employee")
        plt.ylabel("Cost ($)")
        plt.xticks(rotation=45)

        plt.tight_layout()
        plt.savefig("travel_dashboard.png")
        plt.close()

        return df.describe()
