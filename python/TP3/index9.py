ch=input("entrer ch : ")
ch=ch.lower()
ch=ch.replace(" "," ")
inverse= ""
for i in range(len(ch)-1,-1,-1):
    inverse = inverse + ch
if ch == inverse:
    print("palindrome")
else :
    print("non palindrome")