print("Saraksti")

skaitli = [10, 2, 35, 4, 18, 6]
skaitli.append(11)
izdzests = skaitli.pop(0)

summa = 0
skaits = 0
for s in skaitli:
    summa += s
    skaits += 1

vidējais = summa / skaits if skaits > 0 else 0
print(f"Summa: {summa}, Vidējais: {vidējais:.1f}")

para_skaitli = []
for s in skaitli:
    if s % 2 == 0:
        para_skaitli.append(s)
print(f"Pāra skaitļi: {para_skaitli}")
print(f"Pirmie 3: {skaitli[:3]}")
print(f"Pēdējie 2: {skaitli[-2:]}")
print(f"Katrs otrais: {skaitli[::2]}")

print("\nVārdnīcas")

studenti = {
    "Anna": 85,
    "Jānis": 72,
    "Līga": 95
}

studenti["Markuss"] = 78  
studenti["Jānis"] = 80    

for vards, atzime in studenti.items():
    print(f"{vards}: {atzime}")

labakais_students = ""
augstaka_atzime = -1

for vards, atzime in studenti.items():
    if atzime > augstaka_atzime:
        augstaka_atzime = atzime
        labakais_students = vards

print(f"Labākais students: {labakais_students} ({augstaka_atzime})")

print("\nStudenti ar atzīmi >= 80")

studentu_saraksts = [
    {"name": "Anna", "grade": 85},
    {"name": "Jānis", "grade": 80},
    {"name": "Līga", "grade": 95},
    {"name": "Kārlis", "grade": 65}
]

filtrēti = [s for s in studentu_saraksts if s["grade"] >= 80]

for indekss, students in enumerate(filtrēti, start=1):
    print(f"{indekss}. {students['name']} — {students['grade']}")