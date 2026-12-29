class Solution:
    def countLargestGroup(self, n):
        from collections import Counter
        freq = Counter(sum(map(int, str(i))) for i in range(1, n+1))
        biggest = max(freq.values())
        return sum(v == biggest for v in freq.values())
