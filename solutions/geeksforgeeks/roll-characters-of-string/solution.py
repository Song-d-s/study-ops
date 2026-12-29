class Solution:
    def findRollOut(self, s, roll):
        ends = [0]*(len(s)+1)
        for n in roll:
            ends[n] += 1
        out = list(s)
        shift = 0
        for i in range(len(s)-1,-1,-1):
            shift += ends[i+1]
            out[i] = chr((ord(s[i])-97+shift)%26+97)
        return ''.join(out)
