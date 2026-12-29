class Solution:
    def rotateDelete(self, arr):
        n = len(arr)
        i = 0
        for k in range(n//2,0,-1):
            size = n-k+1
            if i>=size-k: i+=1
            i = (i-1)%size
        return arr[i]
