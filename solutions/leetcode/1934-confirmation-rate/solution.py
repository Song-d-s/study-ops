import pandas as pd

def confirmation_rate(signups, confirmations):
    rates = confirmations.action.eq('confirmed').groupby(confirmations.user_id).mean()
    result = signups[['user_id']].copy()
    result['confirmation_rate'] = result.user_id.map(rates).fillna(0).round(2)
    return result
