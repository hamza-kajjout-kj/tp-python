ch = input("entrer une phrase : ")
print(ch.upper())
print(ch.lower())
print(len(ch))


m= ch.split()
print(len(m))

h="aiouye"
c=0
for  i in ch:
    if i in h:
        c +=1
print("le nombre de voyelles est : ",c)

for mo in m :
    print(" ", mo , end=" ")
    

    
