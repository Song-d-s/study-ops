import pandas as pd

def find_improved_efficiency_drivers(drivers, trips):
    df = trips.copy()
    df['rate'] = df.distance_km / df.fuel_consumed
    df['half'] = (pd.to_datetime(df.trip_date).dt.month>6).astype(int)
    avg = df.groupby(['driver_id','half']).rate.mean().unstack().reindex(columns=[0,1]).dropna()
    avg.columns = ['first_half_avg','second_half_avg']
    avg['efficiency_improvement'] = avg.second_half_avg-avg.first_half_avg
    good = avg[avg.efficiency_improvement>0].round(2)
    return drivers.merge(good,on='driver_id').sort_values(['efficiency_improvement','driver_name'],ascending=[False,True])
