import csv

contacts = [
    {"Name": "Amit", "Phone": "9876543210"},
    {"Name": "Anmol", "Phone": "9876543211"},
    {"Name": "Anjali", "Phone": "9876543212"},
    {"Name": "Anish", "Phone": "9876543213"},
    {"Name": "Akash", "Phone": "9876543214"}
]

with open("contacts.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["Name", "Phone"])
    writer.writeheader()
    writer.writerows(contacts)


with open("contacts.csv", "r") as file:
    reader = csv.DictReader(file)

    for contact in reader:
        if contact["Name"].startswith("A"):
            print(contact["Name"], contact["Phone"])