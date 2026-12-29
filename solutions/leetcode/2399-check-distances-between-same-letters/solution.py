class Solution:
    def checkDistances(self, s, distance):
        first = {}
        for i,c in enumerate(s):
            if c in first and i-first[c]-1 != distance[ord(c)-97]:
                return False
            first[c] = i
        return True
