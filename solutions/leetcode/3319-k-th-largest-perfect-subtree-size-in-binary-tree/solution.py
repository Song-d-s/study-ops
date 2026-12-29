class Solution:
    def kthLargestPerfectSubtree(self, root, k):
        sizes = []
        def visit(node):
            if not node:
                return 0
            a,b = visit(node.left),visit(node.right)
            if a<0 or a!=b:
                return -1
            sizes.append(a+b+1)
            return a+b+1
        visit(root)
        return sorted(sizes)[-k] if len(sizes)>=k else -1
