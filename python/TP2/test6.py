a = int(input("Entrez un entier strictement positif A : "))
b = int(input("Entrez un entier strictement positif B : "))

if a > 0 and b > 0:
    if a % b == 0:
        print(f"{a} est divisible par {b}.")
    else:
        print(f"{a} n'est pas divisible par {b}.")
else:
    print("Erreur : A et B doivent être strictement positifs.")