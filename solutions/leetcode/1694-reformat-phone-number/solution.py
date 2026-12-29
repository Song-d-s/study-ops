class Solution:
    def reformatNumber(self, number):
        digits = number.replace(' ', '').replace('-', '')
        out = []
        i = 0
        while len(digits)-i > 4:
            out.append(digits[i:i+3])
            i += 3
        if len(digits)-i == 4:
            out.append(digits[i:i+2])
            i += 2
        out.append(digits[i:])
        return '-'.join(out)
