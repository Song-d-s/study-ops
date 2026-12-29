class Solution:
    def maximumSegmentSum(self, nums, removeQueries):
        n = len(nums)
        ans = [0]*n
        size = [0]*(n+2)
        total = [0]*(n+2)
        best = 0
        for i in reversed(range(n)):
            ans[i] = best
            j = removeQueries[i]+1
            a = j-size[j-1]
            b = j+size[j+1]
            value = total[j-1]+total[j+1]+nums[j-1]
            size[a] = size[b] = b-a+1
            total[a] = total[b] = value
            best = max(best,value)
        return ans
