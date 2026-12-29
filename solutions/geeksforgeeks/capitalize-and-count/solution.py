class Solution:
    def capitalizeAndCount(self, s):
        words = s.split()
        return ' '.join(w[0].upper()+w[1:] for w in words),len(words)
