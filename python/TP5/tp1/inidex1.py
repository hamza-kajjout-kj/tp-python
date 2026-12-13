
t=[23,45,32,8,9,6,56,64]
print(t[0])

print(t[-1])

print(t[2])

t.append(37.5)

t[2]=37.0
t.remove(56.0)

print(len(t))

moyenne=sum(t)/len(t)
print(moyenne)

print("max :" ,max(t))
print("min :" ,min(t))

for i in range(len(t)):
    if i > 45:
        print(i)
