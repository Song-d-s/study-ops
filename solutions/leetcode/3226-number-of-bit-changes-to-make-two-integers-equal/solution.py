class Solution:
    def minChanges(self, n, k):
        return (n ^ k).bit_count() if n & k == k else -1
