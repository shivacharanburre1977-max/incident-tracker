from datetime import datetime
from utils.classifier import detect_severity

class Incident:
    def __init__(self, id, title, description, reported_by, timestamp, assigned_team):
        self.id = id
        self.title = title
        self.description = description
        self.reported_by = reported_by
        self.timestamp = datetime.fromisoformat(timestamp.replace('Z', '+00:00'))
        self.assigned_team = assigned_team
        self._severity = None
        self.type = None
        self.ticket_ids = {}

    def classify(self):
        raise NotImplementedError

    @property
    def severity(self):
        return self._severity

    def __str__(self):
        return f"{self.id} | {self.type} | {self._severity}"


class NetworkIncident(Incident):
    def classify(self):
        self.type = "network"
        self._severity = detect_severity(self.title + " " + self.description)


class AppIncident(Incident):
    def classify(self):
        self.type = "app"
        self._severity = detect_severity(self.title + " " + self.description)


class SecurityIncident(Incident):
    def classify(self):
        self.type = "security"
        self._severity = detect_severity(self.title + " " + self.description)
