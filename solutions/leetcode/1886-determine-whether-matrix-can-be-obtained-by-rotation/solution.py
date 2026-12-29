class Solution:
    def findRotation(self, mat, target):
        for _ in range(4):
            if mat == target:
                return True
            mat = [list(col) for col in zip(*mat[::-1])]
        return False
