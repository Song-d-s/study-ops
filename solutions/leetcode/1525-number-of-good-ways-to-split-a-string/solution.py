class Solution:
    def numSplits(self,s):
        from collections import Counter
        right=Counter(s)
        left=set()
        ans=0
        for x in s:
            left.add(x)
            right[x]-=1
            if not right[x]: del right[x]
            ans+=len(left)==len(right)
        return ans
