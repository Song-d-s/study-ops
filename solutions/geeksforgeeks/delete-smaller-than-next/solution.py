class Solution:
    def deleteElement(self, arr, k):
        stack = []
        for x in arr:
            while k and stack and stack[-1]<x:
                stack.pop()
                k -= 1
            stack.append(x)
        return stack
