#  --1--
patient = {"Identifiant" : "P001 ","Nom" : "Ahmed "," Âge ": 25 ,"taille ": 1.75 , "Poids" :70.5  ,"Groupe sanguin ": "O+ ",}
# print(patient)
# #  --2--
# print(patient["Nom"])
# #  --3--
# print(patient["Âge"])
# #  --4--
# print(patient["Groupe sanguin"])
# #--5--
# print(patient["Poids "])
# #  --6--                                []
patient["sexe "] = "M"
print(patient)
#  --7--                                []

del patient["taille "]
print(patient)
#   --8--  
print(patient.keys())
#   --9--  
print(patient.values())
#   --10--   
for i in patient.items():
    print(i)










