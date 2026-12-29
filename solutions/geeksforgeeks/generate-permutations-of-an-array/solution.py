class Solution:
    def permuteDist(self, arr):
        from itertools import permutations
        return list(map(list,permutations(arr)))
