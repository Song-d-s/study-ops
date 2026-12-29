class Solution:
    def rearrangeArray(self, arr):
        for i in range(1,len(arr)):
            if (i%2 and arr[i]<arr[i-1]) or (not i%2 and arr[i]>arr[i-1]):
                arr[i],arr[i-1] = arr[i-1],arr[i]
        return arr
