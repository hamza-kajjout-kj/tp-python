chaine = input("Donner la chaine principale : ").lower()
motif = input("Donner le motif : ").lower()

trouve = False
position = -1

for i in range(len(chaine) - len(motif) + 1):
    j = 0

    while j < len(motif) and chaine[i + j] == motif[j]:
        j = j + 1

    if j == len(motif):
        trouve = True
        position = i
        break
if trouve:
    print("Motif trouve a la position", position)
else:
    print("Motif non trouve")