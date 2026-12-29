class Solution:
    def asteroidsDestroyed(self, mass, asteroids):
        for x in sorted(asteroids):
            if x>mass:
                return False
            mass += x
        return True
