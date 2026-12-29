class Solution:
    def findXSum(self, nums, k, x):
        from collections import Counter
        from sortedcontainers import SortedList
        lo,hi = SortedList(),SortedList()
        counts = Counter()
        total = 0
        def update(v,d):
            nonlocal total
            key = counts[v],v
            if key in hi:
                hi.remove(key)
                total -= counts[v]*v
            elif counts[v]:
                lo.remove(key)
            counts[v] += d
            if counts[v]:
                lo.add((counts[v],v))
            while lo and (len(hi)<x or lo[-1]>hi[0]):
                a,b = lo.pop()
                hi.add((a,b))
                total += a*b
                if len(hi)>x:
                    a,b = hi.pop(0)
                    lo.add((a,b))
                    total -= a*b
        ans = []
        for i,v in enumerate(nums):
            update(v,1)
            if i>=k:
                update(nums[i-k],-1)
            if i>=k-1:
                ans.append(total)
        return ans
