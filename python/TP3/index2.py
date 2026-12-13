X=int(input("entrer X :"))
N=int(input("entrer N :"))
while N < 0 :
    N = int(input("entrer la valeur de N :"))
p = 1
for i in range(N):
    p = p * X
    
print("la puissance est :" ,p)
