# Exercice 3 : Comparaison des compétences techniques 
#  --1---
groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"} 
commun=groupe_A.intersection(groupe_B)
print("commun" ,commun)

#  ---2---
print(groupe_A.difference(groupe_B))

#  ---3---
print(groupe_B.difference(groupe_A))

#  ---4---

print("total : ",groupe_A.union(groupe_B))  
print("Toutes :", groupe_A | groupe_B)       #same


#  ---5---

print(groupe_A.issubset(groupe_B)) 




