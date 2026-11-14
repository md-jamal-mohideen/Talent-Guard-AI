import pandas as pd

def select_features(data:pd.DataFrame):

    data = data.drop(columns=['EmployeeNumber'])

    X = data.drop(columns=['Attrition'])
    y = data[['Attrition']]
    return X,y

def main():
    from src.components.data_ingestion import load_data
    data =load_data()
    X,y = select_features(data)