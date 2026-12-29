class Solution:
    def displayTable(self,orders):
        from collections import defaultdict,Counter
        d=defaultdict(Counter)
        foods=set()
        for _,t,f in orders:
            d[t][f]+=1
            foods.add(f)
        keys=sorted(foods)
        ans=[['Table']+keys]
        for t in sorted(d,key=int):
            ans.append([t]+[str(d[t][f]) for f in keys])
        return ans
