class Solution:
    def convertToCamelCase(self, s):
        words = s.split()
        return words[0] + ''.join(w[0].upper()+w[1:] for w in words[1:])
