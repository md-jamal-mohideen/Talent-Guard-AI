
from src.components.data_ingestion import load_data
from src.components.data_validation import dataset_check
from src.components.eda import eda_basic
from src.components.visualization import save_charts
from src.components.feature_selection import select_features
from src.components.transform import classify_features
from src.components.train_test_split import split_data
from src.components.preprocessing import encoder_target, creating_pipeline ,preprocess_data
from src.components.model_factory import get_model
from src.components.model_training import model_training_pipeline
from src.components.model_tuner import tune
from src.components.model_evaluation import evaluate_model
from src.components.experiment_tracking import log_experiment
from src.components.prediction_pipeline import main_pred


def main():
    data = load_data()
    dataset_check(data)
    eda_basic(data)
    save_charts(data)
    X,y = select_features(data)
    num,cat,tar=classify_features(data)
    X_train, X_test, y_train, y_test = split_data(X, y)
    print(num,cat)
    preprocess=creating_pipeline(num,cat)
    print("This is preprocess")
    print(preprocess)
    pre=creating_pipeline(num,cat)
    print("lalalallalalalal")
    print(pre)
    X_train,X_test,preprocess=preprocess_data(X_train,X_test,num,cat)
    print('='*102)
    print(num,cat)
    y_train,y_test=encoder_target(y_train,y_test)

    leaderboard,best_model,best_model_name = model_training_pipeline(X_train,y_train,X_test, y_test)
    print(best_model_name,best_model)


    # tune_results = tune(X_train,y_train)
    # print(tune_results)

    model_name,model,best_score,best_params,tuning_score= tune(X_train,y_train).values()
    results = evaluate_model(model,model_name,X_test,y_test)
    #print(results)
    log_experiment(model,model_name,results)# (inga metrics dhan kudukanum metrics results kulla irukum)


    main_pred(best_model_name)


if __name__=='__main__':
    main()
