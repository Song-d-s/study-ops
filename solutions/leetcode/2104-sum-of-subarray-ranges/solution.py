class Solution:
    def subArrayRanges(self, nums):
        def sum_max(values):
            stack = []
            total = 0
            for i,x in enumerate(values+[float('inf')]):
                while stack and values[stack[-1]]<=x:
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += values[j]*(j-left)*(i-j)
                stack.append(i)
            return total
        return sum_max(nums)+sum_max([-x for x in nums])
