class Solution:
    def kruskalsMST(self, V, edges):
        parent=list(range(V))
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        total=0
        for x,y,w in sorted(edges,key=lambda e:e[2]):
            a,b=find(x),find(y)
            if a!=b:
                parent[b]=a
                total+=w
                V-=1
                if V==1: break
        return total
