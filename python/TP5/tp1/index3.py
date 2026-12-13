#      Exercice 3 : Gestion des équipements biomédicaux 

equip = ["ECG", "IRM", "Scanner", "Échographe", "Moniteur multiparamétrique"] 
equip.append( "Défibrillateur")

equip.remove("Scanner")
print(equip)
# --- 4 ---
if "ECG" in equip:
    print("ECG existe")
else:
    print("ECG n'existe ")
    
# --- 5 ---
for i in equip:
    if len(i)>8:
        print(i)
        
# --- 6 ---
print(len(equip))

# --- 7 ---
equip2=list(equip)
print(equip2)

# --- 8 ---
print(equip2)
print(equip)


