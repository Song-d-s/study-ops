class Solution:
    def longestSubarray(self, arr):
        stack = []
        best = 0
        for i, x in enumerate(arr + [float('inf')]):
            while stack and arr[stack[-1]] <= x:
                v = arr[stack.pop()]
                length = i - (stack[-1] if stack else -1) - 1
                if length >= v:
                    best = max(best, length)
            stack.append(i)
        return best
