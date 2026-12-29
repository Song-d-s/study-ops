class Solution:
    def secondHighest(self, s):
        digits = sorted({int(x) for x in s if x.isdigit()})
        return digits[-2] if len(digits) >= 2 else -1
