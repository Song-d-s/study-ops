class Solution:
    def numberOfAlternatingGroups(self, colors):
        n = len(colors)
        return sum(colors[i-1] != x != colors[(i+1)%n] for i,x in enumerate(colors))
