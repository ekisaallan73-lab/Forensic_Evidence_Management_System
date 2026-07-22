from digital_evidence import DigitalEvidence
evidence = DigitalEvidence(
    "E001",
    "USB Flash Drive",
    "Crime Scene A",
    "PDF"
)
report = evidence.display()
with open("report.txt", "w") as file:
    file.write(report)
print(report)
