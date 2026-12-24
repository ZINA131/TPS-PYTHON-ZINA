ID = ["EQ001", "EQ002", "EQ003", "EQ002", "EQ004", "EQ001", "EQ005", "EQ003"]
unique = set(ID)
print(unique)
print(len(unique))
print(len(ID), len(unique))
for i in unique:
    if ID.count(i) > 1:
        print(i)