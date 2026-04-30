import json
from models.incident import NetworkIncident, AppIncident, SecurityIncident
from utils.classifier import detect_type
from services import servicenow, jira, azure_boards
from models.report import ReportGenerator

with open('data/incidents.json') as f:
    data = json.load(f)

incidents = []

for item in data:
    text = item["title"] + " " + item["description"]
    t = detect_type(text)

    if t == "network":
        inc = NetworkIncident(**item)
    elif t == "security":
        inc = SecurityIncident(**item)
    elif t == "app":
        inc = AppIncident(**item)
    else:
        inc = AppIncident(**item)

    inc.classify()

    inc.ticket_ids["snow"] = servicenow.create_ticket(inc)
    inc.ticket_ids["jira"] = jira.create_ticket(inc)
    inc.ticket_ids["azure"] = azure_boards.create_ticket(inc)

    incidents.append(inc)

report = ReportGenerator(incidents)
report.generate_html()

for i in incidents:
    print(i)
