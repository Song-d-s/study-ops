class Solution:
    def huffmanCodes(self, s, f):
        import heapq
        q=[(w,i,None) for i,w in enumerate(f)]
        heapq.heapify(q)
        while len(q)>1:
            a,i,l=heapq.heappop(q)
            b,j,r=heapq.heappop(q)
            heapq.heappush(q,(a+b,min(i,j),(l,r)))
        ans=[]
        def walk(t,path):
            if t is None:
                ans.append(path or "0")
            else:
                walk(t[0],path+"0")
                walk(t[1],path+"1")
        walk(q[0][2],"")
        return ans
