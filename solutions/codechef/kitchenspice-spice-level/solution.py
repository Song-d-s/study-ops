for _ in range(int(input())):
    x=int(input())
    print("MILD" if x<4 else "MEDIUM" if x<7 else "HOT")
