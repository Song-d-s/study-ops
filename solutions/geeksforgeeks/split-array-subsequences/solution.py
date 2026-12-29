class Solution:
    def isPossible(self, arr, k):
        from collections import defaultdict
        from heapq import heappop,heappush
        ends=defaultdict(list)
        for x in arr:
            length=heappop(ends[x-1]) if ends[x-1] else 0
            heappush(ends[x],length+1)
        return all(not h or h[0]>=k for h in ends.values())
