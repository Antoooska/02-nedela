KM_TO_MI = 0.621371
KG_TO_LB = 2.20462
L_TO_GAL = 0.264172
USD_TO_EUR = 0.84235020

print("--- Vienību konvertors ---")
print("1) km <-> mi")
print("2) kg <-> lb")
print("3) L <-> gal")
print("4) USD <-> EUR")

izvele = input("Izvēlies konversiju (1-4): ")

if izvele in ['1', '2', '3', '4']:
    try:
        vertiba = float(input("Ievadi vērtību: "))
        
        if izvele == '1':
            virziens = input("Virziens: 1) km -> mi, 2) mi -> km: ")
            if virziens == '1':
                print(f"{vertiba:.2f} km = {vertiba * KM_TO_MI:.2f} mi")
            else:
                print(f"{vertiba:.2f} mi = {vertiba / KM_TO_MI:.2f} km")
                
        elif izvele == '2':
            virziens = input("Virziens: 1) kg -> lb, 2) lb -> kg: ")
            if virziens == '1':
                print(f"{vertiba:.2f} kg = {vertiba * KG_TO_LB:.2f} lb")
            else:
                print(f"{vertiba:.2f} lb = {vertiba / KG_TO_LB:.2f} kg")
                
        elif izvele == '3':
            virziens = input("Virziens: 1) L -> gal, 2) gal -> L: ")
            if virziens == '1':
                print(f"{vertiba:.2f} L = {vertiba * L_TO_GAL:.2f} gal")
            else:
                print(f"{vertiba:.2f} gal = {vertiba / L_TO_GAL:.2f} L")
                
        elif izvele == '4':
            virziens = input("Virziens: 1) USD -> EUR, 2) EUR -> USD: ")
            if virziens == '1':
                print(f"{vertiba:.2f} USD = {vertiba * USD_TO_EUR:.2f} EUR")
            else:
                print(f"{vertiba:.2f} EUR = {vertiba / USD_TO_EUR:.2f} USD")
                
    except ValueError:
        print("Kļūda: Ievadītā vērtība nav derīgs skaitlis!")
else:
    print("Kļūda: Nepareiza izvēle, lūdzu izvēlies 1, 2, 3 vai 4.")
 