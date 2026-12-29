#!/bin/python3

import math
import os
import random
import re
import sys

MOD = 1000000009
MAX_N = 100005
MAX_K = 26

fact = [1] * (MAX_K + 1)
invFact = [1] * (MAX_K + 1)

for i in range(1, MAX_K + 1):
    fact[i] = (fact[i - 1] * i) % MOD

invFact[MAX_K] = pow(fact[MAX_K], MOD - 2, MOD)
for i in range(MAX_K - 1, -1, -1):
    invFact[i] = (invFact[i + 1] * (i + 1)) % MOD

def nCr(n, r):
    if r < 0 or r > n:
        return 0
    return (fact[n] * invFact[r] % MOD) * invFact[n - r] % MOD

pow_j = [[1] * MAX_N for _ in range(MAX_K + 1)]
for j in range(1, MAX_K + 1):
    curr = 1
    for i in range(1, MAX_N):
        curr = (curr * j) % MOD
        pow_j[j][i] = curr

inv_pow_j2 = [[1] * (MAX_N // 2 + 2) for _ in range(MAX_K + 1)]
for j in range(1, MAX_K + 1):
    j_sq = (j * j) % MOD
    inv_j_sq = pow(j_sq, MOD - 2, MOD)
    curr = 1
    for l in range(MAX_N // 2 + 2):
        inv_pow_j2[j][l] = curr
        curr = (curr * inv_j_sq) % MOD

A = [[0] * (MAX_K + 1) for _ in range(MAX_N)]
for j in range(1, MAX_K + 1):
    running_sum = 0
    for i in range(1, MAX_N):
        if i % 2 == 0:
            l = i // 2
            term = (A[l][j] * inv_pow_j2[j][l]) % MOD
            running_sum = (running_sum + term) % MOD
        sub = (running_sum * pow_j[j][i]) % MOD
        A[i][j] = (pow_j[j][i] - sub + MOD) % MOD

def dortmundDilemma(n, k):
    if k > n or k > 26 or n < 1 or k < 1:
        return 0

    ans = 0
    for j in range(1, k + 1):
        w = (pow_j[j][n] - A[n][j] + MOD) % MOD
        term = (nCr(k, j) * w) % MOD
        if (k - j) % 2 == 1:
            ans = (ans - term + MOD) % MOD
        else:
            ans = (ans + term) % MOD

    ans = (ans * nCr(26, k)) % MOD
    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        k = int(first_multiple_input[1])

        result = dortmundDilemma(n, k)

        fptr.write(str(result) + '\n')

    fptr.close()
