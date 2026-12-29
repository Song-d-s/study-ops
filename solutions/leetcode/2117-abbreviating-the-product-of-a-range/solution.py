class Solution:
    def abbreviateProduct(self, left, right):
        import math
        p = math.prod(range(left,right+1))
        zeros = 0
        while p%10000000000==0:
            p //= 10000000000
            zeros += 10
        while p%10==0:
            p //= 10
            zeros += 1
        if p<10**10:
            return f'{p}e{zeros}'
        k = int(math.log10(p))
        lead = p//10**(k-4)
        if lead<10000:
            lead = p//10**(k-5)
        return f'{lead}...{p%100000:05d}e{zeros}'
