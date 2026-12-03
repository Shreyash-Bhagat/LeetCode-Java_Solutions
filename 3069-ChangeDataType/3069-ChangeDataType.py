# Last updated: 3/12/2026, 6:42:03 pm
import pandas as pd

def changeDatatype(s: pd.DataFrame) -> pd.DataFrame:
    s['grade'] =s['grade'].astype(int)
    return s