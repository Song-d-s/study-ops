import pandas as pd
import re
from string import ascii_letters, ascii_lowercase, ascii_uppercase

def capitalize_content(user_content: pd.DataFrame) -> pd.DataFrame:
    lower = str.maketrans(ascii_uppercase,ascii_lowercase)
    def convert(w):
        if not w or w[0] not in ascii_letters:
            return w
        if re.fullmatch('[a-zA-Z]+(-[a-zA-Z]+)+',w):
            return '-'.join(x.capitalize() for x in w.split('-'))
        return w[0].upper()+w[1:].translate(lower)
    result = user_content.rename(columns={'content_text':'original_text'})
    def format_text(s):
        return ' '.join(convert(w) for w in s.split(' '))
    result['converted_text'] = result.original_text.map(format_text)
    return result
