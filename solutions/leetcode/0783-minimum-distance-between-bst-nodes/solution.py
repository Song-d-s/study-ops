class Solution:
    def minDiffInBST(self, root):
        stack = []
        prev, best = -float('inf'), float('inf')
        while stack or root:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            best = min(best, root.val - prev)
            prev = root.val
            root = root.right
        return best
