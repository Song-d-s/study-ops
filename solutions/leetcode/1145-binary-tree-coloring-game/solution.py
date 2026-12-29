class Solution:
    def btreeGameWinningMove(self,root,n,x):
        parts=[]
        def size(t):
            if not t: return 0
            a,b=size(t.left),size(t.right)
            if t.val==x: parts.extend([a,b,n-a-b-1])
            return a+b+1
        size(root)
        return max(parts)*2>n
