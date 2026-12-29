class Solution:
    def countOperations(self, num1, num2):
        moves = 0
        while num1 and num2:
            if num1 < num2:
                num1,num2 = num2,num1
            moves += num1 // num2
            num1 %= num2
        return moves
