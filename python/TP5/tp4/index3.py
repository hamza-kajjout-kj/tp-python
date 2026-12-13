constantes = {"temperature": 37.2, "frequence_cardiaque": 78,    "frequence_respiratoire": 26,    "saturation_oxygene": 98} 
#  --1--                   
print(constantes)                 
#  --2--      
print(constantes["temperature"])              
#  --3--      []
constantes["frequence_cardiaque"] = 2                
print(constantes)

#  --4--                    
constantes.update({ "pression_arterielle": 1111115}) 
print(constantes)
#  --5--           
for i  in constantes.items():
    print(i)
#  --6--      
s=0
c=0
valeurs = constantes.values()
for i in valeurs:
    if isinstance(i ,(int, float)):
        s += i
        c += 1
if c > 0:
    print("moyenne is : ", s/c)
#  --7--     
noms= list(constantes.keys())   
print(noms)              
