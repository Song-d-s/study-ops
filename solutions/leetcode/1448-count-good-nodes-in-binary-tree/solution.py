class Solution:
    def goodNodes(self,root):
        stack=[(root,root.val)]
        count=0
        while stack:
            node,high=stack.pop()
            count+=node.val>=high
            high=max(high,node.val)
            if node.left: stack.append((node.left,high))
            if node.right: stack.append((node.right,high))
        return count
