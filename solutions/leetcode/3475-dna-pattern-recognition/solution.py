import pandas as pd

def analyze_dna_patterns(samples):
    s = samples.dna_sequence.str
    return samples.assign(
        has_start=s.startswith('ATG').astype(int),
        has_stop=s.endswith(('TAA','TAG','TGA')).astype(int),
        has_atat=s.contains('ATAT',regex=False).astype(int),
        has_ggg=s.contains('GGG',regex=False).astype(int)
    ).sort_values('sample_id')
