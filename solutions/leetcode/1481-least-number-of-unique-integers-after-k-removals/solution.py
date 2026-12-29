class Solution:
    def findLeastNumOfUniqueInts(self,arr,k):
        from collections import Counter
        c=Counter(arr)
        left=len(c)
        for n in sorted(c.values()):
            if n>k: break
            k-=n
            left-=1
        return left
