import pandas as pd
import os
from datetime import datetime

FILE="results/results.xlsx"

def save_to_excel(student_id,score):

    os.makedirs("results",exist_ok=True)

    new_row={

        "Student ID":student_id,
        "Score":score,
        "Date":datetime.now()

    }

    if os.path.exists(FILE):

        df=pd.read_excel(FILE)

        df=pd.concat(
            [df,pd.DataFrame([new_row])],
            ignore_index=True
        )

    else:

        df=pd.DataFrame(
            [new_row],
            columns=["Student ID","Score","Date"]
        )

    df.to_excel(FILE,index=False)


def load_excel():

    if os.path.exists(FILE):

        return pd.read_excel(FILE)

    else:

        return pd.DataFrame(
            columns=["Student ID","Score","Date"]
        )


def clear_excel():

    df=pd.DataFrame(
        columns=["Student ID","Score","Date"]
    )

    df.to_excel(FILE,index=False)