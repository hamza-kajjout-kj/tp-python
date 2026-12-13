#     Exercice 1 : Informations d'un patient 

patient = ("P001", "Ahmed", 25, 1.75, 70.5) 
print(patient)
print(patient[0])
print("name:" , patient[1])
print("age:" ,patient[2])
print("taile :",patient[3])
print("poids : ",patient[4])
print("len :" ,len(patient))



if "Ahmed" in patient:
        print("Ahmed existe")
else:
    print("Ahmed n'existe pas")
    
# patient[25]=18           # error       []

