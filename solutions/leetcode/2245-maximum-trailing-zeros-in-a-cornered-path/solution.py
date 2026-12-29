class Solution:
    def maxTrailingZeros(self, grid):
        def factors(x):
            a = b = 0
            while x%2==0:
                a += 1
                x //= 2
            while x%5==0:
                b += 1
                x //= 5
            return a,b
        n = len(grid[0])
        cells = [[factors(x) for x in row] for row in grid]
        down = [[0,0] for _ in range(n)]
        up = [[0,0] for _ in range(n)]
        for row in cells:
            for j,(a,b) in enumerate(row):
                down[j][0] += a
                down[j][1] += b
        best = 0
        for row in cells:
            left2 = left5 = 0
            right2,right5 = map(sum,zip(*row))
            for j,(a,b) in enumerate(row):
                right2 -= a
                right5 -= b
                up[j][0] += a
                up[j][1] += b
                for x,y in (up[j],down[j]):
                    best = max(best,min(x+left2,y+left5),min(x+right2,y+right5))
                down[j][0] -= a
                down[j][1] -= b
                left2 += a
                left5 += b
        return best
