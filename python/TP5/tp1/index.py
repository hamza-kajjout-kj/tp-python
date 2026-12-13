
#---- sum of two matrix ----


a =[[1,2],[3,4]]
b =[[5,6],[7,8]]
c=[]
for i in range(len(a)):
    row = []
    for j in range(len(a[i])):
        row.append(a[i][j] + b[i][j])
    c.append(row)
print("result : ")
for row in c:
    print(row)
    
    
    
    # --- multiplication ---



a =[[1,2],[3,4]]  
b =[[5,6],[7,8]]   

# dimentions
rows_a = len(a)
cols_a = len(a[0])
rows_b = len(b)
cols_b = len(b[0])

if cols_a != rows_b:
    print("the multiplication in not possible")
else:
    c=[]
    for i in range(rows_a):
        row=[]
        for j in range(cols_b):
            total=0
            for k in range(cols_b):
                total+= a[i][j]*b[i][j]
            row.append(total) 
        c.append(row)
    print("product of matrices : ")
    for row in c:
        print(row)
            
            
        # ----- loop dict----


    #  -- values --
student={"name":"hamza","age":"19","city":"laayone"}    # show th valules of dict
for i in student.values():
    print(i)
    
    
    #   -- keys --
student={"name":"hamza","age":"19","city":"laayone"}      # show name and age and city  
for i in student.keys():
    print(i)
    
    
    #  -- items --
student={"name":"hamza","age":"19","city":"laayone"}      # show name hamza age 19  and city laayoune  
for i in student.keys():
    print(i)
        
        