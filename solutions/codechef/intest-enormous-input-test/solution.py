import sys
f=sys.stdin.buffer
n,k=map(int,f.readline().split())
print(sum(int(x)%k==0 for x in f if x.strip()))
