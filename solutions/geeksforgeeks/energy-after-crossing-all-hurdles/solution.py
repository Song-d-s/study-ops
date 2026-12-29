class Solution:
    def game(self, e, h):
        energy = 0
        for i,(gain,cost) in enumerate(zip(e,h),1):
            energy += gain-cost
            if energy<0: return -1
            energy += i
        return energy
