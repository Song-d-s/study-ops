class Solution:
    def numberOfPairs(self, nums1, nums2, diff):
        from sortedcontainers import SortedList
        s = SortedList()
        ans = 0
        for a,b in zip(nums1,nums2):
            ans += s.bisect_right(a-b+diff)
            s.add(a-b)
        return ans
