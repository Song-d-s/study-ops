class Solution:
    def longestPrefix(self, arr, k):
        rank={v:i for i,v in enumerate(sorted(set(arr)))}
        count=[0]*len(rank)
        first=[0]*(len(arr)+1)
        for i,v in enumerate(arr):
            j=rank[v]
            count[j]+=1
            need=count[j]-k
            if need<=0: continue
            while first[need]<j and count[first[need]]>=need:
                first[need]+=1
            if first[need]<j: return i
        return len(arr)
