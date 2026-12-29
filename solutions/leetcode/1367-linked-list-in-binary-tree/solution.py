class Solution:
    def isSubPath(self,head,root):
        def match(p,t):
            if not p: return True
            if not t or p.val!=t.val: return False
            return match(p.next,t.left) or match(p.next,t.right)
        stack=[root]
        while stack:
            t=stack.pop()
            if not t: continue
            if match(head,t): return True
            stack.extend([t.left,t.right])
        return False
