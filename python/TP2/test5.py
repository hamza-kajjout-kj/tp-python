note = float(input("Entrez une note : "))

if 0 <= note <= 20:
    print("Note valide (dans l'intervalle [0, 20]).")
else:
    print("Note invalide (hors de l'intervalle [0, 20]).")