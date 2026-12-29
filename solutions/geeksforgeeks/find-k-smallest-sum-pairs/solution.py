class Solution:
    def kSmallestPair(self, arr1, arr2, k):
        from heapq import heappush,heappop
        h=[(x+arr2[0],x,0) for x in arr1[:k]]
        ans=[]
        while h and len(ans)<k:
            _,x,j=heappop(h)
            ans.append([x,arr2[j]])
            if j+1<len(arr2): heappush(h,(x+arr2[j+1],x,j+1))
        return ans
