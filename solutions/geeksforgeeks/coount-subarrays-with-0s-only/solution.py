class Solution:
    def noOfSubarrays(self, arr):
        ans = length = 0
        for x in arr:
            length = 0 if x else length+1
            ans += length
        return ans
