import pandas as pd



def classify_features(data:pd.DataFrame):

    numerical_features = data.select_dtypes(
        include=['int64','float64']).columns.tolist()
    numerical_features.remove("EmployeeNumber")
    categorical_features = data.select_dtypes(
        include=['object','string']).columns.tolist()

    categorical_features.remove('Attrition')
    target = 'Attrition'



    return (numerical_features,categorical_features,target)

def main():
    from src.components.data_ingestion import load_data
    data = load_data()
    classify_features(data)


if __name__=='__main__':
    main()