import pandas as pd

def market_analysis(users,orders,items):
    out=users[['user_id','join_date']].rename(columns={'user_id':'buyer_id'})
    counts=orders.loc[orders.order_date.dt.year==2019,'buyer_id'].value_counts()
    out['orders_in_2019']=out.buyer_id.map(counts).fillna(0).astype(int)
    return out
