
ch =input(" entrer ch : ")
rt=""
i=0
while i<len(ch):
    nb = 1
    while  i + nb  < len(ch) and ch[i + nb] == ch[i]:
        nb = nb + 1
    i = i + nb
    rt += ch[i] + str(nb)
print(rt)
        
        
    
