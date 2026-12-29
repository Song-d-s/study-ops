for _ in range(int(input())):
    x=int(input())
    odd=even=0
    for d in range(1,int(x**0.5)+1):
        if x%d==0:
            for v in {d,x//d}:
                odd+=v%2
                even+=1-v%2
    print(odd,even)
