class Solution:
    def findAncestors(self, adj):
        n=len(adj)
        deg=[0]*n
        masks=[0]*n
        for row in adj:
            for y in row: deg[y]+=1
        q=[i for i in range(n) if deg[i]==0]
        for i in q:
            mask=masks[i]|(1<<i)
            for y in adj[i]:
                masks[y]|=mask
                deg[y]-=1
                if not deg[y]: q.append(y)
        ans=[]
        for mask in masks:
            row=[]
            while mask:
                bit=mask&-mask
                row.append(bit.bit_length()-1)
                mask^=bit
            ans.append(row)
        return ans
