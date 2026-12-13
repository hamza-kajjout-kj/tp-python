# Lire la chaîne de caractères
chaine = input("Entrez une chaîne de caractères : ")
inverse = ""


for caractere in chaine:
    inverse = caractere + inverse

print("Chaîne inversée :", inverse)