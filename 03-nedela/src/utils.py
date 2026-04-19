import math

def capitalize(text: str) -> str:
    """Pārveido pirmo burtu uz lielo, pārējos uz mazajiem.
    Args:
        text: Teksts apstrādei
    Returns:
        str: Apstrādāts teksts
    Example: >>> capitalize("hello") -> "Hello"
    """
    return text.capitalize()

def truncate(text: str, max_len: int = 20) -> str:
    """Apgriež tekstu un pievieno '...', ja tas pārsniedz max_len.
    Args:
        text: Teksts, max_len: maksimālais garums
    Returns:
        str: Apgriezts teksts
    """
    return text[:max_len] + "..." if len(text) > max_len else text

def count_words(text: str) -> int:
    """Saskaita vārdus tekstā."""
    return len(text.split())

def clamp(num: float, low: float, high: float) -> float:
    """Ierobežo skaitli norādītajā diapazonā."""
    return max(low, min(num, high))

def is_prime(num: int) -> bool:
    """Pārbauda, vai skaitlis ir pirmskaitlis."""
    if num < 2: return False
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0:
            return False
    return True

def factorial(n: int) -> int:
    """Aprēķina n faktoriālu ar validāciju."""
    if n < 0:
        raise ValueError("Faktoriāls nav definēts negatīviem skaitļiem")
    return math.factorial(n)

def total(numbers: list) -> float:
    """Saskaita saraksta elementus ar for ciklu."""
    result = 0
    for n in numbers:
        result += n
    return result

def average(numbers: list) -> float:
    """Aprēķina vidējo vērtību."""
    if not numbers: return 0
    return total(numbers) / len(numbers)

if __name__ == "__main__":
    print(f"Capitalize: {capitalize('python ir super')}")
    print(f"Truncate: {truncate('Šis ir ļoti garš teikums', 10)}")
    print(f"Is Prime (7): {is_prime(7)}")
    try:
        print(f"Factorial (5): {factorial(5)}")
    except ValueError as e:
        print(f"Kļūda: {e}")