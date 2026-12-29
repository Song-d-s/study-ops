class Solution:
    def mergeArrays(self, nums1, nums2):
        from collections import Counter
        values = Counter()
        for key,v in nums1+nums2:
            values[key] += v
        return [[k,values[k]] for k in sorted(values)]
