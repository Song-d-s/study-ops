import pandas as pd
from decimal import Decimal, ROUND_HALF_UP

def analyze_subscription_conversion(user_activity):
    avg = user_activity.groupby(['user_id','activity_type']).activity_duration.mean().unstack()
    result = avg.reindex(columns=['free_trial','paid']).dropna()
    result = result.apply(lambda col: col.map(lambda x: float(Decimal(str(x)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))))
    result.columns = ['trial_avg_duration','paid_avg_duration']
    return result.reset_index()
