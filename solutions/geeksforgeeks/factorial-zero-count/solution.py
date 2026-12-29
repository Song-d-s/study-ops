class Solution:
    def findAllIntegers(self, n):
        def zeros(x):
            total=0
            while x:
                x//=5
                total+=x
            return total
        lo,hi=1,5*n
        while lo<hi:
            mid=(lo+hi)//2
            if zeros(mid)<n: lo=mid+1
            else: hi=mid
        return list(range(lo,lo+5)) if zeros(lo)==n else []
