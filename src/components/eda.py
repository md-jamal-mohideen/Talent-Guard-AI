import os

import pandas as pd

from src.components.data_ingestion import load_data
from src.config.paths import REPORTS_PATH
os.makedirs(REPORTS_PATH,exist_ok=True)



def eda_basic(data:pd.DataFrame):
    print('\n'+'*'*102)
    print("\nExploratory Data Analysis.center(60)")
    print('='*120)
    print(f'Shapes of the data{data.shape}')
    print('\n'+'*'*102)
    print('\nTarget Variable distribution\n')
    print(data['Attrition'].value_counts())
    print('\n' + '*' * 102)
    print('\nDepartment variable distribution\n')
    print(data['Department'].value_counts())
    print('\n' + '*' * 102)
    print('\n Numerical variable distribution\n')
    print(data.describe())
    print('\n' + '*' * 102)
    print(pd.crosstab(data['OverTime'],data['Attrition']))

    with open(REPORTS_PATH/'dataset_summary.txt','w') as file :
        file.write("=" * 102)
        file.write("\nExploratory Data Analysis".center(102))
        file.write("\n" + "=" * 102)
        file.write(f"\nShape of the data : {data.shape}")
        file.write("\n" + "-" * len("Shape of the data"))
        file.write("\n" + "_" * 70)
        file.write("\nData description\n" + "-" * len("Data description"))
        file.write("\n")
        file.write(data.describe().to_string())
        file.write("\n" + "_" * 70)
        file.write("\nTarget data Attrition\n" + "-" * len("Target data Attrition"))
        file.write("\n")
        file.write(data["Attrition"].value_counts().to_string())
        file.write("\n" + "_" * 70)
        file.write("\nBalance vs unbalanced\n" + "-" * len("Balance vs unbalanced"))
        file.write("\n")
        file.write(str(data["Attrition"].value_counts(normalize=True) * 100))
        file.write("\n" + "_" * 70)
        file.write("\nCrosstab")
        file.write("\n" + "-" * len("Crosstab"))
        file.write("\n")
        file.write(str(pd.crosstab(data["OverTime"], data["Attrition"])))
        file.write("\n" + "_" * 70)




def main():

    data = load_data()
    eda_basic(data)


if __name__=='__main__':
    main()