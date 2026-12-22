# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 4 | Question: 4.2
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

records = [
    {"ID": 1, "Name": "Asha", "Branch": "CSE", "Score": 88, "Status": "Pass"},
    {"ID": 2, "Name": "Ravi", "Branch": "IT", "Score": 72, "Status": "Pass"},
    {"ID": 3, "Name": "Neha", "Branch": "CSE", "Score": 91, "Status": "Pass"},
    {"ID": 4, "Name": "Aman", "Branch": "ECE", "Score": 45, "Status": "Pass"},
    {"ID": 5, "Name": "Isha", "Branch": "IT", "Score": 39, "Status": "Fail"},
    {"ID": 6, "Name": "Karan", "Branch": "CSE", "Score": 67, "Status": "Pass"},
    {"ID": 7, "Name": "Pooja", "Branch": "ECE", "Score": 82, "Status": "Pass"},
    {"ID": 8, "Name": "Dev", "Branch": "IT", "Score": 56, "Status": "Pass"},
    {"ID": 9, "Name": "Mira", "Branch": "CSE", "Score": 74, "Status": "Pass"},
    {"ID": 10, "Name": "Arjun", "Branch": "ECE", "Score": 31, "Status": "Fail"}
]
fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(records)

with open("students.csv", newline="", encoding="utf-8") as file:
    data = list(csv.DictReader(file))
for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = int(row["Score"])

threshold = 50
cleaned = [row for row in data if row["Score"] >= threshold]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("Summary by branch:")
for branch, scores in groups.items():
    print(branch, "mean:", round(sum(scores)/len(scores), 2),
          "min:", min(scores), "max:", max(scores), "count:", len(scores))

with open("students.json", "w", encoding="utf-8") as file:
    json.dump(cleaned, file, indent=4)

root = ET.Element("Students")
for row in cleaned:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("students.xml", encoding="utf-8", xml_declaration=True)

html_rows = "".join(
    "<tr>" + "".join(f"<td>{row[field]}</td>" for field in fields) + "</tr>"
    for row in cleaned
)
html = """<!DOCTYPE html><html><head><meta charset="utf-8"><title>Student Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #777;padding:9px;text-align:left}th{background:#dce8f5}</style>
</head><body><h1>Student Report (Score >= 50)</h1><table><tr>""" + \
       "".join(f"<th>{field}</th>" for field in fields) + "</tr>" + html_rows + \
       "</table></body></html>"
with open("students.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nTotal records: {len(data)}")
print(f"Records meeting threshold ({threshold}): {len(cleaned)}")
print("Created students.csv, students.json, students.xml and students.html.")
