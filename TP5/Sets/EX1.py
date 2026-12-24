service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}
print(service_A)
print(service_B)
print(service_A.intersection(service_B))
print(service_A.difference(service_B))
print(service_B.difference(service_A))
tous = service_A.union(service_B)
print(tous)
print(len(tous))