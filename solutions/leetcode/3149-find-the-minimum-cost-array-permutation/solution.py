class Solution:
    def findPermutation(self, nums):
        from functools import cache
        n = len(nums)
        @cache
        def dp(i,mask):
            if not mask:
                return abs(i-nums[0])
            best = 10000
            for j in range(n):
                if mask>>j&1:
                    best = min(best,abs(i-nums[j])+dp(j,mask^(1<<j)))
            return best
        mask = (1<<n)-2
        ans = [0]
        while mask:
            i = ans[-1]
            for j in range(n):
                if mask>>j&1 and dp(i,mask)==abs(i-nums[j])+dp(j,mask^(1<<j)):
                    ans.append(j)
                    mask ^= 1<<j
                    break
        return ans
