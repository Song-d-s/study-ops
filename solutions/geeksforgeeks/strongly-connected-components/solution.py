class Solution:
    def findSCC(self, adj):
        n=len(adj); rev=[[] for _ in adj]
        for u,row in enumerate(adj):
            for v in row: rev[v].append(u)
        seen=set(); order=[]; ans=[]
        for s in range(n):
            stack=[s]
            while stack:
                u=stack.pop()
                if u<0: order.append(~u)
                elif u not in seen:
                    seen.add(u); stack.append(~u); stack.extend(adj[u])
        for s in reversed(order):
            if s not in seen: continue
            seen.remove(s); comp=[s]
            for u in comp:
                for v in rev[u]:
                    if v in seen: seen.remove(v); comp.append(v)
            ans.append(sorted(comp))
        return sorted(ans)
