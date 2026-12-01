
from src.components.data_ingestion import load_data
from src.components.data_validation import dataset_check
from src.components.eda import eda_basic
from src.components.visualization import save_charts
from src.components.feature_selection import select_features
from src.components.transform import classify_features
from src.components.train_test_split import split_data
from src.components.preprocessing import encoder_target
from src.components.model_factory import get_model
from src.components.model_training import model_training_pipeline

def main():
    data = load_data()
    dataset_check(data)
    eda_basic(data)
    save_charts(data)
    X,y = select_features(data)
    num,cat,tar=classify_features(data)
    X_train,X_test,y_train,y_test = split_data(X,y)
    y_train,y_test=encoder_target(y_train,y_test)
    leaderboard,best_model,best_model_name = model_training_pipeline(X_train,y_train,X_test, y_test)
    print(best_model_name,best_model)


if __name__=='__main__':
    main()
