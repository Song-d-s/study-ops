class Solution:
    def kthCharacter(self, k):
        return chr(ord('a') + (k-1).bit_count() % 26)
