studentdata = {"id1": {"name": "Avika", "class": 7, "Subject intergration": "English, Math, Science"}, 
               "id2": {"name": "Bob", "class": 8, "Subject intergration": "Math, Social studies, PE"},
               "id3": {"name": "Fin", "class": 3, "Subject intergration": "Social Studies, Math, English"},
               "id4": {"name": "Fey", "class": 10, "Subject intergration": "English, PE, Math"},
               "id5": {"name": "Mor", "class": 8, "Subject intergration": "PE, English, Science"}}
result = {}
seen = set()

for studentID, details in studentdata.items():
    unique = (details["name"], details["class"], details["Subject intergration"])
    if unique not in seen:
        seen.add(unique)
        result[studentID] = details

for both in result.items():
    print(both)
