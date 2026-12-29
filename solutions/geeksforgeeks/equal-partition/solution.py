class Solution:
    def equalPartition(self, arr):
        from itertools import combinations
        n=len(arr)
        k=n//2
        target=sum(arr)//2
        left={}
        for j in range(k+1):
            for inds in combinations(range(k),j):
                left[j,sum(arr[i] for i in inds)]=inds
        for j in range(k+1):
            for inds in combinations(range(k,n),j):
                key=(k-j,target-sum(arr[i] for i in inds))
                if key in left:
                    chosen=set(inds+left[key])
                    return [[x for i,x in enumerate(arr) if (i in chosen)==b] for b in (False,True)]
