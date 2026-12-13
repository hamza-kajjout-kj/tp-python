montant_mad = float(input("Entrez le montant en dirhams (MAD) : "))
taux = float(input("Entrez le taux de conversion (MAD vers EUR) : "))

montant_eur = montant_mad * taux
print("Le montant en euros est :", montant_eur)