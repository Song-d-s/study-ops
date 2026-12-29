import pandas as pd

def find_polarized_books(books, reading_sessions):
    g = reading_sessions.groupby('book_id').session_rating
    a = g.agg(['min','max','size'])
    a['rating_spread'] = a['max']-a['min']
    a['polarization_score'] = g.apply(lambda x: (x!=3).mean())
    keep = (a['size']>=5)&(a['min']<=2)&(a['max']>=4)&(a.polarization_score>=0.6)
    out = books.merge(a.loc[keep,['rating_spread','polarization_score']],on='book_id')
    out['polarization_score'] = (out.polarization_score + 1e-12).round(2)
    return out.sort_values(['polarization_score','title'],ascending=False)
