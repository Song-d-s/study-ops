class Solution:
    def kSum(self, nums, k):
        from heapq import heappop,heappush
        total = sum(x for x in nums if x>0)
        a = sorted(map(abs,nums))
        q = [(0,0)]
        for _ in range(k):
            s,i = heappop(q)
            if i<len(a):
                heappush(q,(s+a[i],i+1))
                if i:
                    heappush(q,(s+a[i]-a[i-1],i+1))
        return total-s
