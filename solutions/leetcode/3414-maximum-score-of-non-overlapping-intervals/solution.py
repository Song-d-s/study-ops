class Solution:
    def maximumWeight(self, intervals):
        from bisect import bisect_left
        a = sorted((r,l,w,i) for i,(l,r,w) in enumerate(intervals))
        ends = [x[0] for x in a]
        dp = [[(0,[])]*5]
        for r,l,w,i in a:
            j = bisect_left(ends,l)
            row = dp[-1].copy()
            for k in range(1,5):
                v,ids = dp[j][k-1]
                row[k] = min(row[k],(v-w,sorted(ids+[i])))
            dp.append(row)
        return dp[-1][4][1]
