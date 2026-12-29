class Solution:
    def arrayOperations(self, arr):
        if 0 not in arr: return -1
        return sum(x != 0 and (i == 0 or arr[i-1] == 0) for i,x in enumerate(arr))
