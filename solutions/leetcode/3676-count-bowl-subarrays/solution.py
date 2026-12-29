class Solution:
    def bowlSubarrays(self, nums):
        stack = []
        count = 0
        for i,x in enumerate(nums):
            while stack and nums[stack[-1]]<x:
                count += i-stack.pop()>1
            if stack:
                count += i-stack[-1]>1
            stack.append(i)
        return count
