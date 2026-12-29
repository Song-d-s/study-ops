class Solution:
    def minQueenMoves(self, source: list[int], target: list[int]) -> int:
        if source == target:
            return 0
        dr = abs(source[0] - target[0])
        dc = abs(source[1] - target[1])
        return 1 if dr == 0 or dc == 0 or dr == dc else 2
