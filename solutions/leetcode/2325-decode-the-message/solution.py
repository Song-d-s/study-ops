class Solution:
    def decodeMessage(self, key, message):
        letters = dict.fromkeys(key.replace(' ', ''))
        table = {ch:chr(i+97) for i,ch in enumerate(letters)}
        return ''.join(table.get(ch,' ') for ch in message)
