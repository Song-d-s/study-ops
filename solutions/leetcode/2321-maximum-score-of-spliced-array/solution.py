class Solution:
    def maximumsSplicedArray(self, nums1, nums2):
        def score(a,b):
            gain = best = 0
            for x,y in zip(a,b):
                gain = max(0,gain+y-x)
                best = max(best,gain)
            return sum(a)+best
        return max(score(nums1,nums2),score(nums2,nums1))
