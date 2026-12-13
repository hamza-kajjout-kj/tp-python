jour = int(input("Entrez un entier entre 0 et 6 : "))

if jour == 0:
    print("Dimanche")
elif jour == 1:
    print("Lundi")
elif jour == 2:
    print("Mardi")
elif jour == 3:
    print("Mercredi")
elif jour == 4:
    print("Jeudi")
elif jour == 5:
    print("Vendredi")
elif jour == 6:
    print("Samedi")
else:
    print("Erreur : la valeur doit être comprise entre 0 et 6.")