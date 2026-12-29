for _ in range(int(input())):
    x=int(input())
    print(x-(0 if x<=100 else 25 if x<=1000 else 100 if x<=5000 else 500))
