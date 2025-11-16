import random

class TravelAPI:
    def search_flights(self, employee, destination):
        # Mock flight result
        return {
            "employee": employee,
            "flight_number": f"UA{random.randint(100,999)}",
            "from": "Chicago",
            "to": destination,
            "price": random.randint(300, 900)
        }

    def search_hotels(self, destination):
        hotels = ["Hilton", "Marriott", "Hyatt", "Holiday Inn"]
        return {
            "hotel_name": random.choice(hotels),
            "price_per_night": random.randint(120, 350)
        }
