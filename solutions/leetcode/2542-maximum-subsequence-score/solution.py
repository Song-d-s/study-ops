class Solution:
    def maxScore(self, nums1, nums2, k):
        import heapq
        heap = []
        total = ans = 0
        for b,a in sorted(zip(nums2,nums1),reverse=True):
            heapq.heappush(heap,a)
            total += a
            if len(heap)>k:
                total -= heapq.heappop(heap)
            if len(heap)==k:
                ans = max(ans,total*b)
        return ans
