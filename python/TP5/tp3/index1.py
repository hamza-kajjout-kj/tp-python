service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"} 
print(service_A)
print(service_B)

#  --- 3 ---
commun = service_A.intersection(service_B)
print(commun)

#  --- 4 ---
uniquement_A= service_A.difference(service_B)
print("uniquement_A is :",uniquement_A)

#  --- 5 ---
uniquement_B= service_A.difference(service_A)
print("uniquement_B is :",uniquement_B)
            
#  --- 6 ---
tous=service_A.union(service_B)
print("tous : ",tous)

#  --- 6 ---
print("nombre total :" , len(tous))
