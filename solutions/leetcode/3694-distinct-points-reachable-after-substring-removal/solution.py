class Solution:
    def distinctPoints(self, s, k):
        moves = {'U':1j,'D':-1j,'L':-1,'R':1}
        pos = sum(moves[x] for x in s[:k])
        seen = {pos}
        for i in range(k,len(s)):
            pos += moves[s[i]]-moves[s[i-k]]
            seen.add(pos)
        return len(seen)
