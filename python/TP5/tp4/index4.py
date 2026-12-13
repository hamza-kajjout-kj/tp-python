
# --1--
patients = {    "P001": {        "nom": "Ahmed",        "age": 25,        "temperature": 37.1    }, "P002": {"nom": "Sara",        "age": 30,        "temperature": 36.8    },  "P003": {"nom":"Youssef",        "age": 40,        "temperature": 37.5    }} 
for code,info in patients.items():
    print(code,info)
# --2--      []
print(patients["P002"]["nom"])
# --3--
patients["P004"]= {        "nom": "hamza",        "age": 19,        "temperature": 30   }
print(patients)
# --4--
patients["P001"]["age"] = 15
print(patients)
# --5--
s=0
for i in patients.values():
    s += i["temperature"]
    m = s / len(patients)
print(m)
# --6--
for code,i in patients.items():
    if i["temperature"] > 37.0 :
        print("les patients dont la température enregistrée est supérieure à 37.0. ",code , i["nom"])
# --7--
print(len(patients))