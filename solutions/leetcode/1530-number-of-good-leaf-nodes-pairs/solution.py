class Solution:
    def countPairs(self,root,distance):
        ans=0
        def visit(t):
            nonlocal ans
            if not t: return []
            if not t.left and not t.right: return [1]
            a,b=visit(t.left),visit(t.right)
            ans+=sum(x+y<=distance for x in a for y in b)
            return [x+1 for x in a+b if x<distance]
        visit(root)
        return ans
