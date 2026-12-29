class Solution:
    def countSubarrays(self, arr):
        stack=[]
        ans=0
        for x in arr:
            while stack and stack[-1]>x: stack.pop()
            stack.append(x)
            ans+=len(stack)
        return ans
