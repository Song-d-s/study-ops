class Solution:
    def balancedStringSplit(self, s):
        bal = total = 0
        for ch in s:
            bal += 1 if ch == 'L' else -1
            total += bal == 0
        return total
