class Solution:
    def componentValue(self, nums, edges):
        n = len(nums)
        adj = [[] for _ in nums]
        for i,j in edges:
            adj[i].append(j)
            adj[j].append(i)
        q = [(0,-1)]
        for i,p in q:
            for j in adj[i]:
                if j!=p:
                    q.append((j,i))
        total = sum(nums)
        for count in range(total//max(nums),1,-1):
            if total%count:
                continue
            target = total//count
            sub = nums[:]
            for i,p in reversed(q):
                if sub[i]>target:
                    break
                if sub[i]<target and p>=0:
                    sub[p] += sub[i]
            else:
                return count-1
        return 0
