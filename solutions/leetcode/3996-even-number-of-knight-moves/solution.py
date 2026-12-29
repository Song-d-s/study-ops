class Solution:
    def canReach(self, start: list[int], target: list[int]) -> bool:
        # Every knight move changes color, and the board is connected.
        return sum(start) % 2 == sum(target) % 2
