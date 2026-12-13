#       Exercice 4 : Analyse de plusieurs mesures 

#  --- 1 ---
patient_A= [36.8, 37.2, 37.0, 36.9] 
patient_B= [37.1, 38.0, 37.5, 37.3] 
total = patient_A + patient_B

print(patient_A )
print(patient_B )

#  --- 2 ---
a = sum(patient_A)/len(patient_A)
b = sum(patient_B)/len(patient_B)
s = (a+b)/2
print("la somme " ,s)

#  --- 5 ---

for j in total :
    if j > 37.5:
        print(j)

#  --- 6 ---
patient_A.sort()
patient_B.sort()
print(total)
