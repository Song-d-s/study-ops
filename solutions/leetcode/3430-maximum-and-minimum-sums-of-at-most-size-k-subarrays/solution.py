class Solution:
    def minMaxSubarraySum(self, nums, k):
        def solve(sign):
            stack = [-1]
            total = 0
            for i in range(len(nums)+1):
                while len(stack)>1 and (i==len(nums) or sign*nums[stack[-1]]<=sign*nums[i]):
                    j = stack.pop()
                    a,b = min(k,j-stack[-1]),min(k,i-j)
                    excess = max(0,a+b-k-1)
                    total += nums[j]*(a*b-excess*(excess+1)//2)
                stack.append(i)
            return total
        return solve(1)+solve(-1)
