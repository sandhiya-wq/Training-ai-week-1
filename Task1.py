import csv 
import json 

# ---------- 1. Text file: write names, read back with line numbers ---------- 
names = ["Arun", "Priya", "Rahul", "Divya", "Karthik"] 

with open("names.txt", "w") as f: 
 for name in names: 
    f.write(name + "\n") 

with open("names.txt", "r") as f: 
 for line_no, line in enumerate(f, start=1): 
    print(f"{line_no}. {line.strip()}") 

# ---------- 2. CSV file: write students, read with DictReader ---------- 
students = [ 
 {"name": "Arun", "marks": 45}, 
 {"name": "Priya", "marks": 58}, 
 {"name": "Rahul", "marks": 72}, 
 {"name": "Divya", "marks": 88}, 
 {"name": "Karthik", "marks": 60}, 
] 

with open("students.csv", "w", newline="") as f: 
 writer = csv.DictWriter(f, fieldnames=["name", "marks"]) 
 writer.writeheader() 
 writer.writerows(students) 

above_60 = [] 
with open("students.csv", "r", newline="") as f: 
 reader = csv.DictReader(f) 
 for row in reader: 
    if int(row["marks"]) > 60: # CSV values are strings -> convert 
            above_60.append(f"{row['name']} {row['marks']}") 
print("Above 60: " + " | ".join(above_60)) 

# ---------- 3. JSON file: save and load ---------- 
with open("students.json", "w") as f: 
 json.dump(students, f, indent=2) 

with open("students.json", "r") as f: 
 loaded = json.load(f) 

print("Loaded from JSON:", loaded) 

# ---------- 4. Handling a missing file ---------- 
try: 
 with open("missing.txt", "r") as f:
    print(f.read()) 
except FileNotFoundError: 
 print("missing.txt -> File not found") 