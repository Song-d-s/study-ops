class Solution:
    def simplifiedFractions(self,n):
        from math import gcd
        out=[]
        for b in range(2,n+1):
            for a in range(1,b):
                if gcd(a,b)==1: out.append(f'{a}/{b}')
        return out
