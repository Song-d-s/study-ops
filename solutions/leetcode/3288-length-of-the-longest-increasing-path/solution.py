class Solution:
    def maxPathLength(self, coordinates, k):
        from bisect import bisect_left
        a,b = coordinates[k]
        tails = []
        for x,y in sorted(coordinates,key=lambda t:(t[0],-t[1])):
            if (x-a)*(y-b)>0:
                j = bisect_left(tails,y)
                tails[j:j+1] = [y]
        return len(tails)+1
