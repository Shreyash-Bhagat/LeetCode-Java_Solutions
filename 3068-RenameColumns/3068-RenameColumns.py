# Last updated: 3/12/2026, 6:34:07 pm
import pandas as pd

def renameColumns(students: pd.DataFrame) -> pd.DataFrame:
    return students.rename(columns={'id':'student_id','first':'first_name','last':'last_name','age':'age_in_years'})