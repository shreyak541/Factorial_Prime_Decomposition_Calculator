# Factorial Prime Decomposition Calculator

This Python script computes the **prime factorization of n! (factorial of n)** using **Legendre’s formula**.

---

## What Is Factorial Prime Decomposition?

Factorial prime decomposition expresses the factorial `n!` as a product of prime powers:

n! = p1^e1 * p2^e2 * p3^e3 * ...

Where:
- p1, p2, p3... are prime numbers
- e1, e2, e3... are their exponents, computed using Legendre’s formula.

**Example:**  
For n = 5:  
5! = 120 = 2^3 * 3^1 * 5^1

---

## How It Works

1. Prompts the user for an integer n (n ≥ 2).  
2. Generates all prime numbers up to n.  
3. For each prime p, applies **Legendre’s formula** to compute its exponent in n!:  

   e_p = floor(n/p) + floor(n/p^2) + floor(n/p^3) + ...  

4. Collects all primes with positive exponents.  
5. Prints the prime factorization of n! in the form:  

   `p^e * q^f * ...`

---

## How to Run

Save the file as `factorial_prime_decomposition.py` and run it:

```bash
python factorial_prime_decomposition.py
