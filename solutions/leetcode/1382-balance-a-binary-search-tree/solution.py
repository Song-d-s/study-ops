class Solution:
    def balanceBST(self,root):
        a=[]
        stack=[]
        while root or stack:
            while root:
                stack.append(root)
                root=root.left
            root=stack.pop()
            a.append(root.val)
            root=root.right
        def build(l,r):
            if l>=r: return None
            m=(l+r)//2
            return TreeNode(a[m],build(l,m),build(m+1,r))
        return build(0,len(a))
