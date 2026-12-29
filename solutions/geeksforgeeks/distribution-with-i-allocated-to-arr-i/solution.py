class Solution:
    def isPossible(self, arr):
        n = len(arr)
        return sum(arr)==n*(n+1)//2
