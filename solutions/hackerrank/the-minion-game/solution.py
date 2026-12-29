def minion_game(string):
    n = len(string)
    k = sum(n-i for i,c in enumerate(string) if c in 'AEIOU')
    s = n*(n+1)//2-k
    print('Draw' if s == k else f'Stuart {s}' if s > k else f'Kevin {k}')
