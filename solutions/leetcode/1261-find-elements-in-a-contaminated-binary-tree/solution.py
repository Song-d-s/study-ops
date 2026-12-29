class FindElements:
    def __init__(self,root):
        self.values=set()
        stack=[(root,0)]
        while stack:
            node,v=stack.pop()
            node.val=v
            self.values.add(v)
            if node.left: stack.append((node.left,2*v+1))
            if node.right: stack.append((node.right,2*v+2))
    def find(self,target):
        return target in self.values
