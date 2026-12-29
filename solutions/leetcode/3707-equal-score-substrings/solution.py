class Solution:
    def scoreBalance(self, s):
        values = [ord(c)-96 for c in s]
        total = sum(values)
        left = 0
        for value in values[:-1]:
            left += value
            if left*2 == total:
                return True
        return False
