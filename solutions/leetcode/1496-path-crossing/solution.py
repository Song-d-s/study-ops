class Solution:
    def isPathCrossing(self, path):
        move = {'N': (0,1), 'S': (0,-1), 'E': (1,0), 'W': (-1,0)}
        x = y = 0
        seen = {(0,0)}
        for ch in path:
            dx, dy = move[ch]
            x, y = x+dx, y+dy
            if (x,y) in seen:
                return True
            seen.add((x,y))
        return False
