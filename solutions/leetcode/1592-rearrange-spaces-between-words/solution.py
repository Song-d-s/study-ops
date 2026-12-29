class Solution:
    def reorderSpaces(self, text):
        words = text.split()
        spaces = text.count(' ')
        if len(words) == 1:
            return words[0] + ' ' * spaces
        width, extra = divmod(spaces, len(words)-1)
        return (' '*width).join(words) + ' '*extra
