quantite = int(input("Entrez la quantité achetée : "))
prix_unitaire = float(input("Entrez le prix unitaire : "))

prix_total = quantite * prix_unitaire
reduction = prix_total * 0.15
prix_final = prix_total - reduction

print("Prix total avant réduction :", prix_total)
print("Montant de la réduction :", reduction)
print("Prix final à payer :", prix_final)