class Solution:
    def subarrayRanges(self, arr):
        total = 0
        n = len(arr)
        for sign in (1,-1):
            stack = []
            for i in range(n+1):
                while stack and (i==n or sign*arr[stack[-1]]<=sign*arr[i]):
                    j = stack.pop()
                    left = stack[-1] if stack else -1
                    total += sign*arr[j]*(j-left)*(i-j)
                stack.append(i)
        return total
