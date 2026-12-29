class Solution:
    def largestTimeFromDigits(self,arr):
        from itertools import permutations
        best=''
        for a,b,c,d in permutations(arr):
            if 10*a+b<24 and c<6:
                best=max(best,f'{a}{b}:{c}{d}')
        return best
