class Solution:
    def latestTimeCatchTheBus(self, buses, passengers, capacity):
        passengers.sort()
        j = 0
        for bus in sorted(buses):
            seats = capacity
            while seats and j<len(passengers) and passengers[j]<=bus:
                j += 1
                seats -= 1
        time = bus if seats else passengers[j-1]
        used = set(passengers)
        while time in used:
            time -= 1
        return time
