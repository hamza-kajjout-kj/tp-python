# Exercice 2 : Gestion des mesures cardiaques 


N= [72, 75, 80, 78, 85, 90, 76, 82] 
print(N)
# --- 2 ---

N.append(10)
print(N)
# --- 3 ---

N.sort()
print("coissant :"  ,N)
# --- 4 ---

N.sort(reverse="true")
print("decoissant :"  ,N)
# --- 5 ---

print("nombre de 80 : ", N.count(80))

# --- 6 ---

if 90 in N:
    print(" 90 existe ")
else:
    print(" 90 existe pas")
    
# --- 7 ---
M=[]
for i in N:
    if i > 80:
        M.append(i)
print(M)

# --- 8 ---
moy=sum(N)/len(N)
print(moy)

