class Solution:
    def checkValidCuts(self, n, rectangles):
        for axis in range(2):
            end = -1
            groups = 0
            for rect in sorted(rectangles,key=lambda r:r[axis]):
                if rect[axis]>=end:
                    groups += 1
                end = max(end,rect[axis+2])
            if groups>=3:
                return True
        return False
