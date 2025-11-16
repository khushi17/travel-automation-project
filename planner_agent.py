import json
from travel_api import TravelAPI
from storage import Storage

class TravelPlannerAgent:
    def __init__(self):
        self.api = TravelAPI()
        self.storage = Storage()

    def plan_trip(self, employee, destination):
        flight = self.api.search_flights(employee, destination)
        hotel = self.api.search_hotels(destination)

        itinerary = {
            "employee": employee,
            "destination": destination,
            "flight": flight,
            "hotel": hotel
        }

        self.storage.save_itinerary(itinerary)
        return itinerary

    def run_for_all_employees(self):
        with open("employees.json", "r") as f:
            employees = json.load(f)

        itineraries = []
        for emp in employees:
            result = self.plan_trip(emp["name"], emp["destination"])
            itineraries.append(result)

        return itineraries
