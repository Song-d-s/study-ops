class Solution:
    def distanceTraveled(self, mainTank, additionalTank):
        return 10*(mainTank + min(additionalTank,(mainTank-1)//4))
