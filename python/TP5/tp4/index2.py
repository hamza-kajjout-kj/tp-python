equipements = {"ECG001": "Fonctionnel","IRM001": "En maintenance","SCN001": "Fonctionnel","ECH001": "Hors service"} 
#  --1--                      []
print(equipements)
#  --2--
print(equipements["IRM001"])
#  --3--

equipements[ "DEF001"]="Fonctionnel"
print(equipements)
#  --4--

equipements["ECH001"] =  "En maintenance"
print(equipements)

#  --5--
equipements.pop("SCN001")
print(equipements)
#  --6--
for i ,valeur in equipements.items() :
    if i == "Fonctionnel":
        print( "how many equipements :", i)
        
#  --7--
print("how many equipements :",len(equipements))
#  --8--
c=0
for i in equipements.values():
    if i == "Fonctionnel":
        c += 1
        print(c)







