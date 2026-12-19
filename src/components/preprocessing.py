import pandas  as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler,OneHotEncoder
from sklearn.pipeline import Pipeline
from src.config.paths import DATA_PATH
from src.config.paths import MODEL_PATH
import joblib


def create_numerical_pipeline():
    return Pipeline(steps=[
        ("numerical scaler",StandardScaler())

    ])

def create_categorical_pipeline():
    return Pipeline(steps=[
        ('categorical encoder',OneHotEncoder(handle_unknown="ignore"))
    ])

def creating_pipeline(numerical,categorical):
    preprocessing = ColumnTransformer(
        transformers=[
            ('numerical',create_numerical_pipeline(),numerical),
            ('categorical',create_categorical_pipeline(),categorical)])
    return preprocessing

def preprocess_data(X_train,X_test,numerical,categorical):
    preprocessor =creating_pipeline(numerical,categorical)
    X_train= preprocessor.fit_transform(X_train)
    X_test= preprocessor.transform(X_test)
    X_train=pd.DataFrame(X_train)
    X_test=pd.DataFrame(X_test)

    joblib.dump(preprocessor,MODEL_PATH/'preprocessor.pkl')
    return (X_train,X_test,preprocessor)

def encoder_target(y_train,y_test):
    mapping={

        'Yes':0,
        'No': 1,
    }
    y_train = y_train.replace(mapping)
    y_test = y_test.replace(mapping)
    y_train = y_train.astype("int")
    y_test = y_test.astype("int")
    y_train=y_train.squeeze()
    y_test=y_test.squeeze()
    return y_train,y_test