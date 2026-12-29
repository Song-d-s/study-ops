class Solution:
    def maximumLength(self, nums, k):
        dp = {}
        best = [0]*(k+1)
        for x in nums:
            row = dp.setdefault(x,[0]*(k+1))
            for j in range(k,-1,-1):
                row[j] = 1+max(row[j],best[j-1] if j else 0)
                best[j] = max(best[j],row[j])
        return best[k]
