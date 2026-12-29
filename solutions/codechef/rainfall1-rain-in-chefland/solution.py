for _ in range(int(input())):
    x=int(input())
    print("LIGHT" if x<3 else "MODERATE" if x<7 else "HEAVY")
