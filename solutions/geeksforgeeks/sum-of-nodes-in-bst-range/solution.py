class Solution:
    def nodeSum(self, root, l, r):
        q=[root] if root else []
        ans=0
        for node in q:
            x=node.data
            if l<=x<=r: ans+=x
            if x>=l and node.left: q.append(node.left)
            if x<=r and node.right: q.append(node.right)
        return ans
