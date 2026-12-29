class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        def seconds(clock):
            h, m, s = map(int, clock.split(":"))
            return (60 * h + m) * 60 + s

        return seconds(endTime) - seconds(startTime)
