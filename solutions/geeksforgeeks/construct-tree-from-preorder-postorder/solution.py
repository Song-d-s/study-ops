class Solution:
    def constructTree(self, pre, post):
        root=Node(pre[0])
        stack=[root]
        j=0
        for v in pre[1:]:
            while stack[-1].data==post[j]:
                stack.pop()
                j+=1
            node=Node(v)
            if stack[-1].left is None: stack[-1].left=node
            else: stack[-1].right=node
            stack.append(node)
        return root
