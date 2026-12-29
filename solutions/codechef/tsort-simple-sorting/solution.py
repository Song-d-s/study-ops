import sys
f=sys.stdin.buffer
n=int(f.readline())
a=sorted(map(int,f))
sys.stdout.write("\n".join(map(str,a)))
