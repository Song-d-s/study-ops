class Solution:
    def minNumber(self, nums1, nums2):
        common = set(nums1) & set(nums2)
        if common:
            return min(common)
        a,b = sorted([min(nums1),min(nums2)])
        return a*10+b
