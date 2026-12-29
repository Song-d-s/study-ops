class Solution:
    def findTreeHeight(self, root):
        stack = [(root,0)]
        best = 0
        while stack:
            node,d = stack.pop()
            if not node:
                continue
            best = max(best,d)
            if node.left and node.left.right is node:
                continue
            stack.append((node.left,d+1))
            stack.append((node.right,d+1))
        return best
