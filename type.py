vards = "Antons"           
vecums = 36               
augstums = 1.70           
ir_students = True        
dati = None               
print(f"Vertiba: {vards}, Tips: {type(vards)}")
print(f"Vertiba: {vecums}, Tips: {type(vecums)}")
print(f"Vertiba: {augstums}, Tips: {type(augstums)}")
print(f"Vertiba: {ir_students}, Tips: {type(ir_students)}")
print(f"Vertiba: {dati}, Tips: {type(dati)}")

print("-" * 30)

print(f"Tuksa virkne ir: {bool('')}")      
print(f"Atstarpe virkne ir: {bool(' ')}")  
print(f"Skaitlis 0 ir: {bool(0)}")         
print(f"Skaitlis 0.1 ir: {bool(0.1)}")     

print("-" * 30)

skaitlis_str = "100"
skaitlis_int = int(skaitlis_str)
print(f"Bija '{skaitlis_str}' (str), tagad ir {skaitlis_int} (int)")

pi = 3.99
print(f"Skaitlis {pi} klust par {int(pi)}") 

cena = float("19.99")
print(f"Cena: {cena}")

print("-" * 30)

try:
    
    print(int("sveiki"))
except ValueError:
    print("Kluda: Nevar parveidot tekstu 'sveiki' par veselu skaitli!")

print(f"Vai 0.1 + 0.2 == 0.3? Atbilde: {0.1 + 0.2 == 0.3}") 
print(f"Realais rezultats: {0.1 + 0.2}")