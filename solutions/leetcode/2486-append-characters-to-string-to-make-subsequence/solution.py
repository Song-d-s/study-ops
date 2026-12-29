class Solution:
    def appendCharacters(self, s, t):
        i = 0
        for x in s:
            if i<len(t) and t[i]==x:
                i += 1
        return len(t)-i
