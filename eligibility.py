print("Atbilstības pārbaudītājs")

try:
    vecums_input = input("Ievadi savu vecumu: ")
    vecums = int(vecums_input)

    if vecums < 0:
        print("Kļūda: Vecums nevar būt negatīvs!")
    else:
        ir_aplieciba = input("Vai Tev ir autovadītāja apliecība? (j/n): ").lower() == 'j'
        ir_students = input("Vai Tu esi students? (j/n): ").lower() == 'j'
        ir_veterans = input("Vai Tu esi veterāns? (j/n): ").lower() == 'j'

        print("-" * 20)

        var_balsot = vecums >= 18
        status_balsošana = "Jā" if var_balsot else "Nē"

        var_iret = vecums >= 21 and ir_aplieciba
        if var_iret:
            status_ire = "Jā"
        elif vecums < 21:
            status_ire = "Nē (vecums zem 21)"
        else:
            status_ire = "Nē (nav apliecības)"
  
        ir_seniors = vecums >= 65 or ir_veterans
        status_seniors = "Jā" if ir_seniors else "Nē"

        
        ir_atlaide_stud = (16 <= vecums <= 26) and ir_students
        status_students = "Jā" if ir_atlaide_stud else "Nē"

        print(f"Balsošana: {status_balsošana}")
        print(f"Auto īre: {status_ire}")
        print(f"Senioru atlaide: {status_seniors}")
        print(f"Studentu atlaide: {status_students}")

except ValueError:
    print("Kļūda: Lūdzu, ievadiet vecumu kā veselu skaitli!")