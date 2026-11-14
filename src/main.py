
from src.components.data_ingestion import load_data
from src.components.data_validation import dataset_check
from src.components.eda import eda_basic
from src.components.visualization import save_charts
from src.components.feature_selection import select_features


def main():
    data = load_data()
    dataset_check(data)
    eda_basic(data)
    save_charts(data)
    X,y = select_features(data)




if __name__=='__main__':
    main()
