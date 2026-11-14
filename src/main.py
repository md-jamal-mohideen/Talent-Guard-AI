
from src.components.data_ingestion import load_data
from src.components.data_validation import dataset_check
from src.components.eda import eda_basic
from src.components.visualization import save_charts
from src.components.feature_selection import select_features
from src.components.transform import classify_features

def main():
    data = load_data()
    dataset_check(data)
    eda_basic(data)
    save_charts(data)
    X,y = select_features(data)
    num,cat,tar=classify_features(data)
    print(num,cat,tar)


if __name__=='__main__':
    main()
