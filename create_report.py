from docx import Document
import json

def create_word_report(itineraries_file="itineraries.json", output="Travel_Report.docx"):
    with open(itineraries_file, "r") as f:
        data = json.load(f)

    doc = Document()
    doc.add_heading("Travel Report", level=1)

    for it in data:
        doc.add_heading(it["employee"], level=2)
        doc.add_paragraph(f"Destination: {it['destination']}")
        doc.add_paragraph(f"Flight: {it['flight']['flight_number']} - ${it['flight']['price']}")
        doc.add_paragraph(f"Hotel: {it['hotel']['hotel_name']} - ${it['hotel']['price_per_night']}")
        doc.add_paragraph("")

    doc.save(output)
    print("Saved Word report:", output)

if __name__ == "__main__":
    create_word_report()
