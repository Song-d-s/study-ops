class Solution:
    def longestBalanced(self, s):
        best = 0
        for i in range(len(s)):
            freq = {}
            peak = 0
            for j in range(i,len(s)):
                c = s[j]
                freq[c] = freq.get(c,0)+1
                peak = max(peak,freq[c])
                if peak*len(freq)==j-i+1:
                    best = max(best,j-i+1)
        return best
