class Solution:
    def arrayOfPairs(self, arr):
        return [[arr[i],arr[-i-1]] for i in range((len(arr)+1)//2)]
