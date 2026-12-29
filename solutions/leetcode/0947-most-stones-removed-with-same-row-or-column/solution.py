class Solution:
    def removeStones(self,stones):
        parent={}
        def find(x):
            parent.setdefault(x,x)
            while x!=parent[x]:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        for x,y in stones: parent[find(x)]=find(~y)
        return len(stones)-len({find(x) for x,y in stones})
