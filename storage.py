import json
import os

class Storage:
    def __init__(self, filename="itineraries.json"):
        self.filename = filename
        if not os.path.exists(filename):
            with open(filename, "w") as f:
                json.dump([], f)

    def save_itinerary(self, itinerary):
        data = self.load_itineraries()
        data.append(itinerary)
        with open(self.filename, "w") as f:
            json.dump(data, f, indent=4)

    def load_itineraries(self):
        with open(self.filename, "r") as f:
            return json.load(f)
