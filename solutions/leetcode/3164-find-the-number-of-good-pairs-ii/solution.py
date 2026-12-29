class Solution:
    def numberOfPairs(self, nums1, nums2, k):
        from collections import Counter
        a = Counter(x//k for x in nums1 if x%k==0)
        limit = max(a,default=0)
        total = 0
        for x,count in Counter(nums2).items():
            total += count*sum(a.get(i,0) for i in range(x,limit+1,x))
        return total
