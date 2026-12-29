class Solution:
    def minimumPlatform(self, arr, dep, days, k):
        from heapq import heappush,heappop
        heap = []
        for d,a,b in sorted(zip(days,arr,dep)):
            while heap and heap[0]<=(d,a): heappop(heap)
            heappush(heap,(d,b))
            if len(heap)>k: return False
        return True
