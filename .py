elevi = ["Ana", "Bogdan", "Carmen", "Darius", "Elena"]
note  = [9, 7, 10, 4, 8]

elev_nou        = "Felix"
nota_elev_nou   = 6
elev_de_sters   = "Darius"

interogari_nume = ["Ana", "Mara", "Elena", "stop"]

absente = [1, 0, 2, 3, 0]


for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")


nota_max = max(note)
nota_min = min(note)

elevi_max = [elevi[i] for i in range(len(elevi)) if note[i] == nota_max]
elevi_min = [elevi[i] for i in range(len(elevi)) if note[i] == nota_min]

print("Nota maximă:", nota_max, "->", elevi_max)
print("Nota minimă:", nota_min, "->", elevi_min)


media = sum(note) / len(note)
print(f"Media clasei este: {media:.2f}")


for i in range(len(note)):
    note[i] = min(note[i] + 1, 10)


elevi.append(elev_nou)
note.append(nota_elev_nou)


if elev_de_sters in elevi:
    poz = elevi.index(elev_de_sters)
    elevi.pop(poz)
    note.pop(poz)


print("\nLista actualizată:")
for i in range(len(elevi)):
    print(f"{elevi[i]} are nota {note[i]}")


print("\nCăutări:")
i = 0
while i < len(interogari_nume) and interogari_nume[i] != "stop":
    nume = interogari_nume[i]
    if nume in elevi:
        poz = elevi.index(nume)
        print(f"{nume} are nota {note[poz]}")
    else:
        print(f"{nume} nu există în listă")
    i += 1


promovati = 0
respingi = 0
for n in note:
    if n >= 5:
        promovati += 1
    else:
        respingi += 1

print("\nPromovați:", promovati)
print("Respinși:", respingi)


note_promovati = [n for n in note if n >= 5]

if len(note_promovati) > 0:
    media_promovati = sum(note_promovati) / len(note_promovati)
    print(f"Media promovaților este: {media_promovati:.2f}")
else:
    print("Nu există elevi promovați.")
    
