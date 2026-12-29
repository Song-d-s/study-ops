class Solution:
    def numTriplets(self,nums1,nums2):
        from collections import Counter
        def count(a,b):
            squares=Counter(x*x for x in a)
            return sum(squares[x*y] for i,x in enumerate(b) for y in b[:i])
        return count(nums1,nums2)+count(nums2,nums1)
