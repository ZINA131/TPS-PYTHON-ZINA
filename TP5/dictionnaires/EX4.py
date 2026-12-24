patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}
print(patients)
print(patients["P002"]["nom"])
print(patients["P003"]["temperature"])
patients["P004"] = {"nom": "Salma", "age": 22, "temperature": 37.2}
patients["P001"]["age"] = 26
s = 0
for p in patients.values():
    s += p["temperature"]
print(s / len(patients))
for id_p, infos in patients.items():
    if infos["temperature"] > 37.0:
        print(id_p, infos["nom"])
print(len(patients))