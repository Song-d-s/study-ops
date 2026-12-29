class Solution:
    def countTestedDevices(self, batteryPercentages):
        tested = 0
        for value in batteryPercentages:
            if value > tested:
                tested += 1
        return tested
