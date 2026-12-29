import pandas as pd

def find_students_who_improved(scores):
    ordered = scores.sort_values('exam_date')
    grouped = ordered.groupby(['student_id','subject'])['score']
    result = grouped.agg(first_score='first', latest_score='last').reset_index()
    return result[result.latest_score > result.first_score]
