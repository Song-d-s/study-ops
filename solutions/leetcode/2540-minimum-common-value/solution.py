class Solution:
    def getCommon(self, nums1, nums2):
        common = set(nums1).intersection(nums2)
        return min(common, default=-1)
