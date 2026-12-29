class Solution:
    def circularLIS(self, arr):
        from bisect import bisect_left
        n=len(arr)
        values=arr+arr
        best=0
        for i,x in enumerate(arr):
            tails=[x]
            for y in values[i+1:i+n]:
                if y<=x: continue
                j=bisect_left(tails,y)
                if j==len(tails): tails.append(y)
                else: tails[j]=y
            best=max(best,len(tails))
        return best
