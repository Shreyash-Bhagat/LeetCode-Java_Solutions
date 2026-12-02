# Last updated: 2/12/2026, 10:51:02 pm
import pandas as pd

def dropMissingData(s: pd.DataFrame) -> pd.DataFrame:
    return s[~(s['name'].isna()).drop(columns=['student_id','name','age'])]

    # c[~(c['email'].duplicated().drop(columns=['customer_id','name','email']))]