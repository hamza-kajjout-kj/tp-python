


ch =input(" entrer ch : ")
rt=""
i=0
while i<len(ch):
    nb = 1
    while i + nb < len(ch)  and ch[i] == ch[i + nb]:
        nb = nb + 1
    rt += ch[i] + str(nb) 
    i = i + nb
print(rt)
