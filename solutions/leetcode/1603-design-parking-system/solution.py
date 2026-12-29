class ParkingSystem:
    def __init__(self, big, medium, small):
        self.free = [0, big, medium, small]

    def addCar(self, carType):
        if self.free[carType] == 0:
            return False
        self.free[carType] -= 1
        return True
