class Solution:
    def maximumWhiteTiles(self, tiles, carpetLen):
        tiles.sort()
        j = covered = best = 0
        for a,b in tiles:
            end = a+carpetLen
            while j<len(tiles) and tiles[j][1]<end:
                x,y = tiles[j]
                covered += y-x+1
                j += 1
            extra = max(0,end-tiles[j][0]) if j<len(tiles) else 0
            best = max(best,covered+extra)
            if best>=carpetLen:
                return carpetLen
            covered -= b-a+1
        return best
