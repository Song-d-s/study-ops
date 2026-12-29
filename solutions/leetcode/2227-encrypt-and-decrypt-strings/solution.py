class Encrypter:
    def __init__(self, keys, values, dictionary):
        from collections import Counter
        self.mapping = dict(zip(keys,values))
        self.count = Counter(self.encrypt(w) for w in dictionary)

    def encrypt(self, word1):
        try:
            return ''.join(self.mapping[c] for c in word1)
        except KeyError:
            return ''

    def decrypt(self, word2):
        return self.count[word2]
