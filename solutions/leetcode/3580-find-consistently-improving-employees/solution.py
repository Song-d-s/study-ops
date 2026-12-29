import pandas as pd

def find_consistently_improving_employees(employees, performance_reviews):
    df = performance_reviews.sort_values('review_date').groupby('employee_id').tail(3).copy()
    g = df.groupby('employee_id').rating
    prev = g.shift()
    first = g.shift(2)
    df['improvement_score'] = df.rating-first
    good = df[(df.rating>prev)&(prev>first)]
    return employees.merge(good[['employee_id','improvement_score']],on='employee_id').sort_values(['improvement_score','name'],ascending=[False,True])
