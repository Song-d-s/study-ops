class Solution:
    def minOperations(self, b):
        from math import gcd
        seen=set()
        ans=1
        for i in range(len(b)):
            if i in seen: continue
            k=0
            while i not in seen:
                seen.add(i)
                i=b[i]-1
                k+=1
            ans=ans*k//gcd(ans,k)
        return ans%1000000007
