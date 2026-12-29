class Solution:
    def treeQueries(self, root, queries):
        ans = {}
        for rev in (False,True):
            best = 0
            stack = [(root,0)]
            while stack:
                node,d = stack.pop()
                ans[node.val] = max(ans.get(node.val,0),best)
                best = max(best,d)
                kids = (node.left,node.right)
                for child in kids[::-1] if rev else kids:
                    if child:
                        stack.append((child,d+1))
        return [ans[q] for q in queries]
