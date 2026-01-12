import pandas as pd
from pathlib import Path

def ingestion():
    """ This function reads a csv file and stores it as a pandas dataframe"""
    file_path = Path(__file__).resolve().parents[1]
    file_path = file_path / "data" / "raw" / "orders.csv"
    df = pd.read_csv(file_path, delimiter=',')
    return df

if __name__=='__main__':
    df = ingestion()
    print("Input DataFrame analysis report")
    print(f"The input dataframe has {df.shape[0]} rows and {df.shape[1]} columns")
    print(f"The column names are", f"{df.columns}", sep='\n')
    print(f"The datatype of the columns are", f"{df.dtypes}", sep='\n')
    df.info()
