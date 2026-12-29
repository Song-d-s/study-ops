class Solution:
    def minimumOperations(self, grid):
        count = 0
        for col in zip(*grid):
            prev = col[0]
            for x in col[1:]:
                prev = max(x,prev+1)
                count += prev-x
        return count
