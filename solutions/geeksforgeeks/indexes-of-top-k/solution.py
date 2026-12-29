class Solution:
    def topKIndices(self, arr, k):
        groups = {}
        for i,x in enumerate(arr):
            groups.setdefault(x,[]).append(i)
        return [i for x in sorted(groups,reverse=True)[:k] for i in groups[x]]
