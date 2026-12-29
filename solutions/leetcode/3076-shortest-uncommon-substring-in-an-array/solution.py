class Solution:
    def shortestSubstrings(self, arr):
        from collections import Counter
        sets = [{s[i:j] for i in range(len(s)) for j in range(i+1,len(s)+1)} for s in arr]
        freq = Counter(x for group in sets for x in group)
        return [min((x for x in group if freq[x]==1),key=lambda s:(len(s),s),default='') for group in sets]
