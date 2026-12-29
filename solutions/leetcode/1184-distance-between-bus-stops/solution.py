class Solution:
    def distanceBetweenBusStops(self, distance, start, destination):
        a, b = sorted((start, destination))
        forward = sum(distance[a:b])
        return min(forward, sum(distance) - forward)
