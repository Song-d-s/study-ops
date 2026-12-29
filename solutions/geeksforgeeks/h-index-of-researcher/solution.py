class Solution:
    def hIndex(self, citations):
        n = len(citations)
        freq = [0]*(n+1)
        for c in citations:
            freq[min(n,c)] += 1
        count = 0
        for h in range(n,-1,-1):
            count += freq[h]
            if count >= h:
                return h
