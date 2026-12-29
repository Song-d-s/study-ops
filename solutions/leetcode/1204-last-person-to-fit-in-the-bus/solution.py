import pandas as pd

def last_passenger(queue):
    ordered=queue.sort_values('turn')
    return ordered.loc[ordered.weight.cumsum()<=1000,['person_name']].tail(1)
