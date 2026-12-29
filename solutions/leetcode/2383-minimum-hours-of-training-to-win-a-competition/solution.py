class Solution:
    def minNumberOfHours(self, initialEnergy, initialExperience, energy, experience):
        hours = max(0, sum(energy)+1-initialEnergy)
        xp = initialExperience
        for x in experience:
            if xp <= x:
                hours += x+1-xp
                xp = x+1
            xp += x
        return hours
