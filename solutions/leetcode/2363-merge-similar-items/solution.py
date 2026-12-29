class Solution:
    def mergeSimilarItems(self, items1, items2):
        from collections import Counter
        total = Counter()
        for v,w in items1+items2:
            total[v] += w
        return [[v,total[v]] for v in sorted(total)]
