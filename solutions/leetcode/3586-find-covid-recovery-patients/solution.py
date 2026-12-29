import pandas as pd

def find_covid_recovery_patients(patients, covid_tests):
    df = covid_tests.copy()
    df['test_date'] = pd.to_datetime(df.test_date)
    first = df[df.result=='Positive'].groupby('patient_id').test_date.min()
    df['days'] = (df.test_date-df.patient_id.map(first)).dt.days
    later = df[(df.result=='Negative') & (df.days>0)]
    result = later.groupby('patient_id').days.min().rename('recovery_time')
    return patients.merge(result,on='patient_id').sort_values(['recovery_time','patient_name'])
