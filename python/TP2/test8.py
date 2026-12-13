# On utilise uniquement deux variables : 'maximum' et 'x'
maximum = int(input("Entrez l'entier 1 : "))

x = int(input("Entrez l'entier 2 : "))
if x > maximum:
    maximum = x

x = int(input("Entrez l'entier 3 : "))
if x > maximum:
    maximum = x

x = int(input("Entrez l'entier 4 : "))
if x > maximum:
    maximum = x

print("Le plus grand entier est :", maximum)