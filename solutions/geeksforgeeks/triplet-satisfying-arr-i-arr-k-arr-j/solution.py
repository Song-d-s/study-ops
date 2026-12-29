class Solution:
    def hasGeekyTriplet(self, arr):
        stack = []
        middle = float('-inf')
        for x in reversed(arr):
            if x<middle: return True
            while stack and stack[-1]<x:
                middle = stack.pop()
            stack.append(x)
        return False
