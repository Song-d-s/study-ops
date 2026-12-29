import pandas as pd

def find_inventory_imbalance(stores, inventory):
    g = inventory.sort_values('price').groupby('store_id')
    df = g.agg(most_exp_product=('product_name','last'),cheapest_product=('product_name','first'),low=('quantity','first'),high=('quantity','last'),n=('product_name','nunique'))
    df = df[(df.n>=3)&(df.low>df.high)].copy()
    df['imbalance_ratio'] = ((200*df.low+df.high)//(2*df.high))/100
    out = stores.merge(df.drop(columns=['low','high','n']),on='store_id')
    return out.sort_values(['imbalance_ratio','store_name'],ascending=[False,True])
