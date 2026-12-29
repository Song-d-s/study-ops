class Solution:
    def increasingBST(self, root):
        dummy = tail = TreeNode(0)
        stack = []
        while root or stack:
            while root:
                stack.append(root)
                root = root.left
            root = stack.pop()
            root.left = None
            tail.right = root
            tail = root
            root = root.right
        return dummy.right
