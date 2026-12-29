class Solution:
    def maxBitonic(self, arr):
        n = len(arr)
        i = 0
        best = arr[0]
        while i < n-1:
            start = i
            while i+1<n and arr[i]<arr[i+1]: i+=1
            while i+1<n and arr[i]==arr[i+1]: i+=1
            while i+1<n and arr[i]>arr[i+1]: i+=1
            best = max(best,sum(arr[start:i+1]))
            if i+1<n and arr[i]==arr[i+1]: i+=1
        return best
