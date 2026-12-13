# ---1---
rapport = """Patient : AhmedExamen : ECGFrequence cardiaque : 78Resultat : Normal""" 
# ---2---
print(len(rapport))
# ---3---
a=rapport.count("ECGF")
print(a)
# ---4---
if "Normal" in rapport:
    print(" normal est existe dans le rapport")
# ---5---
b=rapport.replace("Normal","À vérifier par ")
print("\n5. Nouveau rapport :\n",b)
# ---6---
lignes=rapport.splitlines()
print("\n6. Liste des lignes :\n",lignes)

