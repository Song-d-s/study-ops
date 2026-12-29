class Solution:
    def minStoneSum(self, piles, k):
        import heapq
        h = [-x for x in piles]
        heapq.heapify(h)
        for _ in range(k):
            heapq.heapreplace(h,h[0]//2)
        return -sum(h)
