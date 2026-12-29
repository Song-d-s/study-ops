class Solution:
    def countAlternatingSubarrays(self, nums):
        ans = run = 0
        prev = None
        for x in nums:
            run = run+1 if x!=prev else 1
            prev = x
            ans += run
        return ans
