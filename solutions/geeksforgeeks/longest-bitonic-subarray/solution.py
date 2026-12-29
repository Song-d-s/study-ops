class Solution:
    def bitonic(self, arr):
        up = down = best = 1
        for a,b in zip(arr,arr[1:]):
            up = up+1 if a<=b else 1
            down = down+1 if a>=b else up
            best = max(best,down)
        return best
