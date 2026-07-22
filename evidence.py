class Evidence:
    def __init__(self, evidence_id, item, location):
        self.evidence_id = evidence_id
        self.item = item
        self.location = location
    def display(self):
        return f"ID: {self.evidence_id}\nItem: {self.item}\nLocation{self.location}"