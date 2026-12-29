class Solution:
    def isCousins(self, root, x, y):
        level = [(root, None)]
        while level:
            parents = [p for node,p in level if node.val in (x,y)]
            if parents:
                return len(parents) == 2 and parents[0] is not parents[1]
            level = [(child, node) for node, _ in level for child in (node.left,node.right) if child]
        return False
