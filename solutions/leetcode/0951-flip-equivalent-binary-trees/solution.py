class Solution:
    def flipEquiv(self,root1,root2):
        def f(a,b):
            if not a or not b: return a is b
            if a.val!=b.val: return False
            if f(a.left,b.left) and f(a.right,b.right): return True
            return f(a.left,b.right) and f(a.right,b.left)
        return f(root1,root2)
