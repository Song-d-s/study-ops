class Solution:
    def numberOfWeakCharacters(self, properties):
        best = count = 0
        for a,d in sorted(properties,key=lambda p:(-p[0],p[1])):
            count += d < best
            best = max(best,d)
        return count
