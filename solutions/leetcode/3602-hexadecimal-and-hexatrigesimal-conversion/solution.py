class Solution:
    def concatHex36(self, n):
        x = n**3
        digits = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        suffix = ''
        while x:
            x,d = divmod(x,36)
            suffix = digits[d]+suffix
        return format(n*n,'X') + suffix
