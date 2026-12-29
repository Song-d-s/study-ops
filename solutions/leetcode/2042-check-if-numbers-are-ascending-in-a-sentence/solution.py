class Solution:
    def areNumbersAscending(self, s):
        previous = -1
        for word in s.split():
            if word.isdigit():
                n = int(word)
                if n <= previous:
                    return False
                previous = n
        return True
