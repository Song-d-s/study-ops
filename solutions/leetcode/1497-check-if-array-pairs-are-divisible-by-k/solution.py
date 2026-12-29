class Solution:
    def canArrange(self,arr,k):
        from collections import Counter
        c=Counter(x%k for x in arr)
        for r,n in c.items():
            if r==(-r)%k and n%2: return False
            if c[-r%k]!=n: return False
        return True
