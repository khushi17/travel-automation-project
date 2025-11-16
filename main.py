from planner_agent import TravelPlannerAgent
from analytics_agent import AnalyticsAgent

def main():
    print("Running Travel Planner Agent...")
    planner = TravelPlannerAgent()
    itineraries = planner.run_for_all_employees()
    print("Trips Planned Successfully!\n")

    print("Generating Analytics Dashboard...")
    analytics = AnalyticsAgent()
    summary = analytics.generate_dashboard()

    print("\nDashboard saved as: travel_dashboard.png")
    print("Itineraries saved as: itineraries.json")
    print("\nSummary Statistics:")
    print(summary)

if __name__ == "__main__":
    main()
