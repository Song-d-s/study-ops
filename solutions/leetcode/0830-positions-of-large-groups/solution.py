class Solution:
    def largeGroupPositions(self, s):
        start = 0
        groups = []
        for i in range(1, len(s)+1):
            if i == len(s) or s[i] != s[start]:
                if i - start >= 3:
                    groups.append([start, i-1])
                start = i
        return groups
