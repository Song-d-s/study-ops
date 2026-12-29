class Solution:
    def numPrimeArrangements(self, n):
        from math import factorial, isqrt
        primes = sum(all(x % d for d in range(2, isqrt(x)+1)) for x in range(2, n+1))
        return factorial(primes) * factorial(n-primes) % 1000000007
