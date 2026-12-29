import pandas as pd

def find_golden_hour_customers(restaurant_orders):
    df = restaurant_orders.copy()
    t = pd.to_datetime(df.order_timestamp).dt.strftime('%H:%M:%S')
    df['peak'] = t.between('11:00:00','14:00:00') | t.between('18:00:00','21:00:00')
    g = df.groupby('customer_id')
    a = g.agg(total_orders=('order_id','size'),peak_hour_percentage=('peak','mean'),average_rating=('order_rating','mean'))
    good = (a.total_orders>=3)&(a.peak_hour_percentage>=0.6)&(a.average_rating>=4)&(g.order_rating.count()*2>=a.total_orders)
    a['peak_hour_percentage'] = (a.peak_hour_percentage*100+0.5).astype(int)
    a['average_rating'] = (a.average_rating+1e-10).round(2)
    return a[good].reset_index().sort_values(['average_rating','customer_id'],ascending=False)
