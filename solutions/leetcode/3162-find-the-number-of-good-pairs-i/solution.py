class Solution:
    def numberOfPairs(self, nums1, nums2, k):
        return sum(a % (b*k) == 0 for a in nums1 for b in nums2)
