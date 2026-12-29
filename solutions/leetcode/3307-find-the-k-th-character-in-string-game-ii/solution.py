class Solution:
    def kthCharacter(self, k, operations):
        shift = sum(v for i,v in enumerate(operations) if (k-1)>>i&1)
        return chr(97+shift%26)
