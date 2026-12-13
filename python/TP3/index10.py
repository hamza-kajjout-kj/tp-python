n = int(input("Entrez un entier positif : "))

temp = n
somme = 0

# Extraire chaque chiffre
while temp > 0:
  chiffre = temp % 10

  # Calculer la factorielle avec une boucle
  fact = 1
  for i in range(1, chiffre + 1):
    fact *= i

  somme += fact
  temp //= 10

# Vérification finale
if n > 0 and somme == n:
    print(f"{n} est un nombre fort.")
else:
    print(f"{n} n'est pas un nombre fort.")