class Solution:
    def maximumScore(self, nums, k):
        n = len(nums)
        m = max(nums)
        score = [0]*(m+1)
        for p in range(2,m+1):
            if not score[p]:
                for j in range(p,m+1,p):
                    score[j] += 1
        stack = []
        left = [-1]*n
        right = [n]*n
        for i,x in enumerate(nums):
            while stack and score[nums[stack[-1]]]<score[x]:
                right[stack.pop()] = i
            if stack:
                left[i] = stack[-1]
            stack.append(i)
        ans = 1
        mod = 1000000007
        for i in sorted(range(n),key=nums.__getitem__,reverse=True):
            take = min(k,(i-left[i])*(right[i]-i))
            ans = ans*pow(nums[i],take,mod)%mod
            k -= take
            if not k:
                break
        return ans
