class Solution:
    def canAttend(self, arr):
        arr.sort()
        return all(arr[i-1][1]<=arr[i][0] for i in range(1,len(arr)))
