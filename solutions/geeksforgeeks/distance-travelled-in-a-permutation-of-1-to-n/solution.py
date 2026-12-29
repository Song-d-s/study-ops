class Solution:
    def distance(self, arr):
        pos = [0]*len(arr)
        for i,x in enumerate(arr): pos[x-1]=i
        return sum(abs(a-b) for a,b in zip(pos,pos[1:]))
