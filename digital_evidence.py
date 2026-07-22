from evidence import Evidence
class DigitalEvidence(Evidence):
    def __init__(self, evidence_id, item, location, file_type):
        super().__init__(evidence_id, item, location)
        self.file_type = file_type
    def display(self):
        return f"{super().display()}\nFile_type: {self.file_type}"