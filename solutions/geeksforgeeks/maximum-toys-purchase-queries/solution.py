class Solution:
    def maximumToys(self, arr, queries):
        from bisect import bisect_right
        order=sorted(range(len(arr)),key=arr.__getitem__)
        rank={}
        p=[0]
        for j,i in enumerate(order):
            rank[i+1]=j
            p.append(p[-1]+arr[i])
        ans=[]
        for money,k,*broken in queries:
            skip=0
            for j in sorted({rank[i] for i in broken}):
                if p[j+1]>money: break
                money+=arr[order[j]]
                skip+=1
            ans.append(bisect_right(p,money)-1-skip)
        return ans
