class Solution:
    def sumOfLargestPrimes(self, s):
        from math import isqrt
        def prime(x):
            return x>1 and all(x%i for i in range(2,isqrt(x)+1))
        values = {int(s[i:j]) for i in range(len(s)) for j in range(i+1,len(s)+1)}
        return sum(sorted(filter(prime,values),reverse=True)[:3])
