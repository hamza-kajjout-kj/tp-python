import math

a = float(input("Entrez a : "))
b = float(input("Entrez b : "))
c = float(input("Entrez c : "))

if a == 0:
    if b != 0:
        x = -c / b
        print("Équation du 1er degré. Solution unique : x =", x)
    else:
        if c == 0:
            print("Infinité de solutions dans R.")
        else:
            print("Aucune solution dans R.")
else:
    delta = b**2 - 4*a*c
    if delta > 0:
        x1 = (-b - math.sqrt(delta)) / (2 * a)
        x2 = (-b + math.sqrt(delta)) / (2 * a)
        print(f"Deux solutions réelles distinctes : x1 = {x1} et x2 = {x2}")
    elif delta == 0:
        x0 = -b / (2 * a)
        print("Une solution réelle double : x0 =", x0)
    else:
        print("Aucune solution réelle (discriminant négatif).")

