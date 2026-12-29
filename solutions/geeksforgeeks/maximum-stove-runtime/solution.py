class Solution:
    def maximumTime(self, amt, k):
        if len(amt)<k: return 0
        total=sum(amt)
        for v in sorted(amt,reverse=True):
            if v*k<=total: break
            total-=v
            k-=1
        return total//k
