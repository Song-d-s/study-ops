class Solution:
    def smallestNumber(self, num):
        if num<=0:
            return -int(''.join(sorted(str(-num),reverse=True)))
        digits = sorted(str(num))
        i = next(i for i,d in enumerate(digits) if d!='0')
        digits[0],digits[i] = digits[i],digits[0]
        return int(''.join(digits))
