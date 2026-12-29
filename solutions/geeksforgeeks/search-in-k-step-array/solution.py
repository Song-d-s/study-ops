class Solution:
    def findStepKeyIndex(self, arr, k, x):
        i = 0
        while i<len(arr):
            if arr[i]==x:
                return i
            if k==0:
                return -1
            i += (abs(arr[i]-x)+k-1)//k
        return -1
