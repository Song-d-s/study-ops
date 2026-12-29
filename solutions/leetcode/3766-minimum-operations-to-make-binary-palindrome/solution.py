class Solution:
    def minOperations(self, nums):
        from bisect import bisect_left
        pals = [x for x in range(2*max(nums)+2) if bin(x)[2:]==bin(x)[2:][::-1]]
        ans = []
        for x in nums:
            i = bisect_left(pals,x)
            ans.append(min(pals[i]-x,x-pals[i-1]))
        return ans
