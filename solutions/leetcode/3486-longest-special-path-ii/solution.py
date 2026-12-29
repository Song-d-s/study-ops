class Solution:
    def longestSpecialPath(self, edges, nums):
        adj = [[] for _ in nums]
        for x,y,w in edges:
            adj[x].append((y,w))
            adj[y].append((x,w))
        stack = [(0,-1,0,-1,-1)]
        last = {}
        path = []
        best = (0,-1)
        while stack:
            i,p,d,a,b = stack.pop()
            x = nums[i]
            if p==-2:
                last[x] = a
                path.pop()
                continue
            prev = last.get(x,-1)
            stack.append((i,-2,0,prev,0))
            last[x] = len(path)
            path.append(d)
            a,b,_ = sorted((a,b,prev),reverse=True)
            best = max(best,(d-path[b+1],b+1-len(path)))
            for j,w in adj[i]:
                if j!=p:
                    stack.append((j,i,d+w,a,b))
        return [best[0],-best[1]]
