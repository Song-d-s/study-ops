class Solution:
    def sortArray(self, arr):
        for i in range(len(arr)):
            while arr[i] != i+1:
                j = arr[i]-1
                arr[i],arr[j] = arr[j],arr[i]
        return arr
