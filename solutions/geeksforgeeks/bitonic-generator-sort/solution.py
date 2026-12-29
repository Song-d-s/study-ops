class Solution:
    def bitonicGenerator(self, arr):
        arr[:] = sorted(arr[::2])+sorted(arr[1::2],reverse=True)
        return arr
