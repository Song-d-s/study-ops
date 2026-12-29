class Solution:
    def minOperations(self,nums1,nums2):
        a,b=sum(nums1),sum(nums2)
        if a>b: return self.minOperations(nums2,nums1)
        d=b-a
        if not d: return 0
        gains=[6-x for x in nums1]+[x-1 for x in nums2]
        for i,x in enumerate(sorted(gains,reverse=True),1):
            d-=x
            if d<=0: return i
        return -1
