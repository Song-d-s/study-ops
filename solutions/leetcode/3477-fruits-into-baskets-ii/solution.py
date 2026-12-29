class Solution:
    def numOfUnplacedFruits(self, fruits, baskets):
        unplaced = 0
        for fruit in fruits:
            for i,cap in enumerate(baskets):
                if cap >= fruit:
                    baskets[i] = 0
                    break
            else:
                unplaced += 1
        return unplaced
