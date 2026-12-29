class Solution:
    def minOperations(self, nums):
        stack = [0]
        ans = 0
        for x in nums:
            while stack[-1]>x:
                stack.pop()
            if stack[-1]<x:
                stack.append(x)
                ans += 1
        return ans
