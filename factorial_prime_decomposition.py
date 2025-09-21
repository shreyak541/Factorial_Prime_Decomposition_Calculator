def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def generate_primes(n):
    return [p for p in range(2, n+1) if is_prime(p)]

def prime_exponent_in_factorial(n, p): # Legendre's formula to find exponent of prime in n!
    exp = 0
    power = p
    while power <= n:
        exp += n // power
        power *= p
    return exp

def factorial_prime_decomposition(n):
    primes = generate_primes(n)
    decomposition = {}
    for p in primes:
        exp = prime_exponent_in_factorial(n, p)
        if exp > 0:
            decomposition[p] = exp
    return decomposition

print("          Factorial Prime Decomposition Calculator          ")
print("------------------------------------------------------------")

try:
    n = int(input("\nEnter a number (n): "))
    if n < 2:
        print("Please enter an integer >= 2.")
        exit()
except ValueError:
    print("Invalid input. Please enter a valid integer.")
    exit()

decomposition = factorial_prime_decomposition(n)

print(f"\nPrime factorization of {n}! is:")
factorization_str = " * ".join([f"{p}^{e}" for p, e in decomposition.items()])
print(factorization_str)
