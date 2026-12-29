class Solution:
    def maxConsecutive(self, bottom, top, special):
        floors = [bottom-1]+sorted(special)+[top+1]
        return max(b-a-1 for a,b in zip(floors,floors[1:]))
