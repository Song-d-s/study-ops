class Solution:
    def reorderedPowerOf2(self,n):
        a=sorted(str(n))
        return any(a==sorted(str(1<<i)) for i in range(31))
