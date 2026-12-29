class Solution:
    def findKthSmall(self, arr, k):
        lo, hi = k, k+len(arr)
        while lo < hi:
            mid = (lo+hi)//2
            missing = mid - sum(x <= mid for x in arr)
            if missing < k:
                lo = mid+1
            else:
                hi = mid
        return lo
