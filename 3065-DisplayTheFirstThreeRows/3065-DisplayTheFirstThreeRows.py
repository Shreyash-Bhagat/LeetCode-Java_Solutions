# Last updated: 2/12/2026, 9:42:08 pm
import pandas as pd

def selectFirstRows(employees: pd.DataFrame) -> pd.DataFrame:
    return employees.head(3)