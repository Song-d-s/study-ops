class Solution:
    def countAsterisks(self, s):
        return sum(part.count('*') for part in s.split('|')[::2])
