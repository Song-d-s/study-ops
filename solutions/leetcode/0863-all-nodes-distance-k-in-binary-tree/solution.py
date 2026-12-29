class Solution:
    def distanceK(self,root,target,k):
        from collections import defaultdict
        adj=defaultdict(list)
        def visit(node):
            for child in (node.left,node.right):
                if child:
                    adj[node].append(child)
                    adj[child].append(node)
                    visit(child)
        visit(root)
        seen={target}
        level=[target]
        for _ in range(k):
            level=[y for x in level for y in adj[x] if y not in seen]
            seen.update(level)
        return [node.val for node in level]
