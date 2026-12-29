class Solution:
    def maximumImportance(self, n, roads):
        degree = [0]*n
        for a,b in roads:
            degree[a] += 1
            degree[b] += 1
        return sum(i*d for i,d in enumerate(sorted(degree),1))
