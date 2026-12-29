class Solution:
    def smallestFromLeaf(self,root):
        stack=[(root,'')]
        best='{'
        while stack:
            node,s=stack.pop()
            s=chr(97+node.val)+s
            if not node.left and not node.right: best=min(best,s)
            if node.left: stack.append((node.left,s))
            if node.right: stack.append((node.right,s))
        return best
