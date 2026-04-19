import random

def spelet_speli():
    while True:
        uzminamais_skaitlis = random.randint(1, 100)
        meginajumi = 0
        maksimalie_meginajumi = 10
        
        print("\nEsmu iedomājies skaitli no 1 līdz 100")
        print(f"Tev ir {maksimalie_meginajumi} mēģinājumi to uzminēt.")

        while meginajumi < maksimalie_meginajumi:
            ievade = input(f"Mēģinājums {meginajumi + 1}/{maksimalie_meginajumi}. Tavs minējums: ")
            
            if not ievade.isdigit():
                print("Kļūda: Lūdzu, ievadi veselu skaitli!")
                continue
            
            minejums = int(ievade)
            meginajumi += 1
            
            if minejums < uzminamais_skaitlis:
                print("Par mazu!")
            elif minejums > uzminamais_skaitlis:
                print("Par lielu!")
            else:
                print(f"Apsveicu! Tu uzminēji skaitli {uzminamais_skaitlis} ar {meginajumi}. mēģinājumu!")
                break
        else:
            print(f"Diemžēl mēģinājumi beidzās. Pareizais skaitlis bija {uzminamais_skaitlis}.")

        velreiz = input("Vai vēlies spēlēt vēlreiz? (j/n): ").lower()
        if velreiz != 'j':
            print("Paldies par spēli! Atā!")
            break

if __name__ == "__main__":
    spelet_speli()