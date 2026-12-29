class Solution:
    def prevSmaller(self, arr):
        stack=[]
        ans=[]
        for x in arr:
            while stack and stack[-1]>=x: stack.pop()
            ans.append(stack[-1] if stack else -1)
            stack.append(x)
        return ans
