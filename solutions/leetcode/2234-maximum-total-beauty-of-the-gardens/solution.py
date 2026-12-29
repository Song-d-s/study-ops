class Solution:
    def maximumBeauty(self, flowers, newFlowers, target, full, partial):
        from bisect import bisect_left
        from itertools import accumulate
        a = sorted(min(x,target) for x in flowers)
        n = len(a)
        p = list(accumulate(a,initial=0))
        i = bisect_left(a,target)
        best = 0
        j = i
        while i>=0:
            budget = newFlowers-(n-i)*target+p[n]-p[i]
            if budget<0:
                break
            j = min(j,i)
            while j and a[j-1]*j-p[j]>budget:
                j -= 1
            level = min(target-1,(p[j]+budget)//j) if j else 0
            best = max(best,(n-i)*full+level*partial)
            i -= 1
        return best
