class Solution:
    def countPoints(self, rings):
        rods = [set() for _ in range(10)]
        for color, rod in zip(rings[::2],rings[1::2]):
            rods[int(rod)].add(color)
        return sum(len(colors) == 3 for colors in rods)
