class Solution:
    def search(self, pat, txt):
        import re
        return [m.start() for m in re.finditer('(?='+re.escape(pat)+')', txt, re.I)]
