nom1 = input("Nom de la personne 1 : ")
age1 = int(input("Âge de la personne 1 : "))

nom2 = input("Nom de la personne 2 : ")
age2 = int(input("Âge de la personne 2 : "))

nom3 = input("Nom de la personne 3 : ")
age3 = int(input("Âge de la personne 3 : "))

if age1 >= age2 and age1 >= age3:
    print("La personne la plus âgée est :", nom1)
elif age2 >= age1 and age2 >= age3:
    print("La personne la plus âgée est :", nom2)
else:
    print("La personne la plus âgée est :", nom3)