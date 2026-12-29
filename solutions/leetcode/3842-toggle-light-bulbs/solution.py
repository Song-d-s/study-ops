class Solution:
    def toggleLightBulbs(self, bulbs):
        on = set()
        for b in bulbs:
            on ^= {b}
        return sorted(on)
