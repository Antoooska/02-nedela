import sys

# Pārbaudām, vai ir ievadīts arguments
if len(sys.argv) < 2:
    print("Kļūda: Lūdzu, norādiet skaitli N (piemēram: python fizzbuzz.py 15)")
else:
    try:
        n = int(sys.argv[1])
        
        for i in range(1, n + 1):
            # Svarīga secība: vispirms pārbaudām dalāmību ar abiem (3 un 5)
            if i % 3 == 0 and i % 5 == 0:
                print("FizzBuzz", end=", " if i < n else "\n")
            elif i % 3 == 0:
                print("Fizz", end=", " if i < n else "\n")
            elif i % 5 == 0:
                print("Buzz", end=", " if i < n else "\n")
            else:
                print(i, end=", " if i < n else "\n")
                
    except ValueError:
        print("Kļūda: Arguments N nav derīgs skaitlis!")