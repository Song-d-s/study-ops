class Solution:
    def processQueries(self, arr, queries):
        n = len(arr)
        up = list(range(n))
        down = list(range(n))
        for i in range(n-2,-1,-1):
            if arr[i]<=arr[i+1]: up[i]=up[i+1]
            if arr[i]>=arr[i+1]: down[i]=down[i+1]
        return [down[up[l]]>=r for l,r in queries]
