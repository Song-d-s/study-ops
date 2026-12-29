class Solution:
    def primeSubOperation(self, nums):
        from bisect import bisect_left
        limit = max(nums)
        prime = [True]*(limit+1)
        primes = [0]
        for x in range(2,limit+1):
            if prime[x]:
                primes.append(x)
                for v in range(x*x,limit+1,x):
                    prime[v] = False
        prev = 0
        for x in nums:
            if x<=prev:
                return False
            prev = x-primes[bisect_left(primes,x-prev)-1]
        return True
