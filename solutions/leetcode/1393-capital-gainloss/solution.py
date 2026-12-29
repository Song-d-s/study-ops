import pandas as pd

def capital_gainloss(stocks):
    changes=stocks.price.where(stocks.operation.eq('Sell'),-stocks.price)
    totals=changes.groupby(stocks.stock_name).sum()
    return totals.rename('capital_gain_loss').reset_index()
