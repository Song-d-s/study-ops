class Solution:
    def earliestSecondToMarkIndices(self, nums, changeIndices):
        from heapq import heappush,heappop
        m = len(changeIndices)
        first = {}
        for i,x in enumerate(changeIndices):
            first.setdefault(x-1,i)
        total = sum(nums)+len(nums)
        def ok(t):
            heap = []
            free = 0
            saved = 0
            for i in range(t-1,-1,-1):
                x = changeIndices[i]-1
                if first[x]!=i or nums[x]<=1:
                    free += 1
                    continue
                heappush(heap,nums[x]-1)
                saved += nums[x]-1
                if free:
                    free -= 1
                else:
                    saved -= heappop(heap)
                    free += 1
            return total-saved<=t
        lo,hi = len(nums),m+1
        while lo<hi:
            mid = (lo+hi)//2
            if ok(mid):
                hi = mid
            else:
                lo = mid+1
        return lo if lo<=m else -1
