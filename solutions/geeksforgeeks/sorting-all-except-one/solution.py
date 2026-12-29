class Solution:
    def sortExceptK(self, arr, k):
        fixed = arr.pop(k)
        arr.sort()
        arr.insert(k,fixed)
        return arr
