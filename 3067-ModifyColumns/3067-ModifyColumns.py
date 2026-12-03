# Last updated: 3/12/2026, 6:31:37 pm
import pandas as pd

def modifySalaryColumn(e: pd.DataFrame) -> pd.DataFrame:
    e['salary'] = e['salary']*2
    return e