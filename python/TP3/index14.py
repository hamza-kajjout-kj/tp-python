chaine = input("Entrez une chaîne de caractères : ")
resultat = ""

for caractere in chaine:
    if caractere not in resultat:
        resultat += caractere

print("Chaîne sans doublons :", resultat)