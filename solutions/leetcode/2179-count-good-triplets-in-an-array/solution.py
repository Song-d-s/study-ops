class Solution:
    def goodTriplets(self, nums1, nums2):
        from sortedcontainers import SortedList
        pos = {v:i for i,v in enumerate(nums2)}
        seen = SortedList()
        ans = 0
        for i,v in enumerate(nums1):
            j = pos[v]
            left = seen.bisect_left(j)
            right = len(nums1)-j-1-(i-left)
            ans += left*right
            seen.add(j)
        return ans
