class Solution:
    def minMeetingRooms(self, start, end):
        end.sort()
        rooms = j = 0
        for t in sorted(start):
            if t >= end[j]:
                j += 1
            else:
                rooms += 1
        return rooms
