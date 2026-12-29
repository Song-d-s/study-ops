class Solution:
    def processQueries(self,queries,m):
        a=list(range(1,m+1))
        ans=[]
        for x in queries:
            i=a.index(x)
            ans.append(i)
            a.insert(0,a.pop(i))
        return ans
