class Solution:
    def minimumRecolors(self, blocks, k):
        count = best = blocks[:k].count('W')
        for i in range(k,len(blocks)):
            count += (blocks[i] == 'W') - (blocks[i-k] == 'W')
            best = min(best,count)
        return best
