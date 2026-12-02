# Last updated: 2/12/2026, 10:35:24 pm
import pandas as pd

def dropDuplicateEmails(c: pd.DataFrame) -> pd.DataFrame:
    return c[~(c['email'].duplicated().drop(columns=['customer_id','name','email']))]
    # return c