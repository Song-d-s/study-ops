class Solution:
    def longestZigZag(self,root):
        stack=[(root,0,0)]
        ans=0
        while stack:
            t,l,r=stack.pop()
            ans=max(ans,l,r)
            if t.left: stack.append((t.left,r+1,0))
            if t.right: stack.append((t.right,0,l+1))
        return ans
