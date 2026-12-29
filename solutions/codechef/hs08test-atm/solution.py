from decimal import Decimal
x,y=map(Decimal,input().split())
cost=x+Decimal("0.50")
if x%5==0 and cost<=y:
    y-=cost
print(format(y,".2f"))
