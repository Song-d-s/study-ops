class Solution:
    def maxJump(self, stones):
        return max((b-a for a,b in zip(stones,stones[2:])),default=stones[1]-stones[0])
