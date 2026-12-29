class Solution:
    def removeCharacter(self, s, pos):
        return s[:pos]+s[pos+1:]
