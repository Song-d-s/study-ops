class Solution:
    def elevatorRequests(self, n: int, requests: list[int]) -> int:
        elapsed = floor = 0
        for destination in requests:
            elapsed += abs(destination - floor)
            floor = destination
        return elapsed
