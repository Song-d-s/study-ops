import pandas as pd

def seasonal_sales_analysis(products, sales):
    df = sales.merge(products,on='product_id')
    seasons = ['Winter','Spring','Summer','Fall']
    df['season'] = pd.to_datetime(df.sale_date).dt.month.map(lambda m: seasons[m%12//3])
    df['revenue'] = df.quantity * df.price
    sums = df.groupby(['season','category'],as_index=False).agg(total_quantity=('quantity','sum'),total_revenue=('revenue','sum'))
    sums['total_revenue'] = sums.total_revenue.astype(float).round(2)
    ranked = sums.sort_values(['season','total_quantity','total_revenue','category'],ascending=[True,False,False,True])
    return ranked.drop_duplicates('season')
