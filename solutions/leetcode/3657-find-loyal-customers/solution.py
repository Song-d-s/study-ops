import pandas as pd

def find_loyal_customers(customer_transactions):
    df = customer_transactions.copy()
    df['date'] = pd.to_datetime(df.transaction_date)
    df['purchase'] = df.transaction_type.eq('purchase')
    g = df.groupby('customer_id')
    span = (g.date.max()-g.date.min()).dt.days
    valid = (g.purchase.sum()>=3)&(span>=30)&(5*g.purchase.sum()>4*g.size())
    return valid[valid].index.to_frame(index=False)
