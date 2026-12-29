class Solution:
    def pickGifts(self, gifts, k):
        from math import isqrt
        from heapq import heapify, heapreplace
        heap = [-v for v in gifts]
        heapify(heap)
        for _ in range(k):
            heapreplace(heap,-isqrt(-heap[0]))
        return -sum(heap)
