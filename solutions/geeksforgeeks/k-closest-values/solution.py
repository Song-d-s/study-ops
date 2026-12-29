class Solution:
    def getKClosest(self, root, target, k):
        from heapq import nsmallest
        q=[root]
        vals=[]
        for node in q:
            vals.append(node.data)
            if node.left: q.append(node.left)
            if node.right: q.append(node.right)
        return nsmallest(k,vals,key=lambda x:(abs(x-target),x))
