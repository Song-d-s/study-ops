class Solution:
    def sumEvenGrandparent(self,root):
        stack=[(root,False,False)]
        ans=0
        while stack:
            node,p,g=stack.pop()
            if g: ans+=node.val
            for child in (node.left,node.right):
                if child: stack.append((child,node.val%2==0,p))
        return ans
