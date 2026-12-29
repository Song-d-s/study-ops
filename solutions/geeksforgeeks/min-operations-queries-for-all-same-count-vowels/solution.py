class Solution:
    def minOperation(self, s, queries):
        from itertools import accumulate
        pref=[list(accumulate((c==v for c in s),initial=0)) for v in 'aeiou']
        ans=[]
        for l,r in queries:
            counts=[p[r+1]-p[l] for p in pref]
            size=max(max(counts),(r-l+5)//5)
            ans.append(5*size-sum(counts))
        return ans
