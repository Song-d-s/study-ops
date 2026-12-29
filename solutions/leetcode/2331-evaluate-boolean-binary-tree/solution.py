class Solution:
    def evaluateTree(self, root):
        if root.val < 2:
            return bool(root.val)
        if root.val == 2:
            return self.evaluateTree(root.left) or self.evaluateTree(root.right)
        return self.evaluateTree(root.left) and self.evaluateTree(root.right)
