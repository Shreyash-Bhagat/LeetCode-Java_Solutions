# Last updated: 2/12/2026, 9:54:10 pm
import pandas as pd

def selectData(students: pd.DataFrame) -> pd.DataFrame:
    return students[(students['student_id'] == 101)][["name","age"]]