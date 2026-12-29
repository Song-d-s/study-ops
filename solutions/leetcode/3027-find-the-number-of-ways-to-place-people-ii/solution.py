class Solution:
    def numberOfPairs(self, points):
        points.sort(key=lambda p:(p[0],-p[1]))
        ans = 0
        for i,(x,y) in enumerate(points):
            high = -float('inf')
            for _,z in points[i+1:]:
                if high<z<=y:
                    ans += 1
                    high = z
                    if z==y:
                        break
        return ans
