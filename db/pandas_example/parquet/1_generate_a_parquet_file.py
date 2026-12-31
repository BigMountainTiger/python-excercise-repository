
import pandas as pd
import numpy as np


def run():

    students = {
        'id': [1, 2, 3],
        'name': ['Alice', 'Bob', 'Charlie'],
        'score': [90, 85, 88]
    }

    df = pd.DataFrame(students)
    df = df.convert_dtypes(dtype_backend="pyarrow")
    print(df)
    df.info()

    file_name = 'student.parquet'
    df.to_parquet(f'{file_name}')


if __name__ == '__main__':
    run()
