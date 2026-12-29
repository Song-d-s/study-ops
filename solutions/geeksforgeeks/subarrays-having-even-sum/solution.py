class Solution:
    def countEvenSum(self, arr):
        freq = [1,0]
        p = ans = 0
        for x in arr:
            p ^= x&1
            ans += freq[p]
            freq[p] += 1
        return ans
