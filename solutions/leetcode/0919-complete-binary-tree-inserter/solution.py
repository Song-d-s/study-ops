class CBTInserter:
    def __init__(self,root):
        self.a=[root]
        for node in self.a:
            if node.left: self.a.append(node.left)
            if node.right: self.a.append(node.right)
    def insert(self,val):
        i=len(self.a)
        p=self.a[(i-1)//2]
        node=TreeNode(val)
        if i%2: p.left=node
        else: p.right=node
        self.a.append(node)
        return p.val
    def get_root(self):
        return self.a[0]
