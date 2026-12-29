class Solution:
    def divisibilityArray(self, word, m):
        result = []
        value = 0
        for c in word:
            value = (value*10+int(c))%m
            result.append(int(value==0))
        return result
