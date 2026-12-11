
import joblib

import pandas as pd
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, AdaBoostClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV

from sklearn.metrics import (accuracy_score,precision_score,recall_score,f1_score)
from sklearn.naive_bayes import GaussianNB
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from imblearn.pipeline import Pipeline
from imblearn.over_sampling import SMOTE

from src.components.model_factory import get_model
from src.config.paths import MODEL_PATH,REPORTS_PATH

models ={'Random_forest':get_model()['Random-forest-classifier'],
        'Logistic_regression':get_model()['Logistic Regression'],
        'Gradient_boosting':get_model()['Gradientboosting'],
        'Adaboosting':get_model()['Adaboostclassifier'],
        'Decision_trees':get_model()['DecisionTreeClassifier'],
        'K_neighbors':get_model()['K_neighbors'],
        'Gaussian':get_model()['GaussianNB']}

parameter_grid = {
    'Random_forest':{
        'model__n_estimators':[100,200],
        'model__max_depth':[10,12]
    },
    'Logistic_regression':{
        'model__random_state':[42]
    },
    'Gradient_boosting':{
        'model__max_depth':[5,8],
        'model__learning_rate':[0.1,0.2],
        'model__n_estimators':[150]
    },
    'Adaboosting':{
        'model__n_estimators':[100,200],
        'model__learning_rate':[0.1,0.2]
    },
    'Decision_trees':{
        'model__max_depth':[8,10,15]

    },
    'K_neighbors':{
        'model__n_neighbors':[5,7,10]
    },
    'Gaussian':{
        'model__var_smoothing': [1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4]
    }
}



def tune(X_train,y_train):
    tuning_results = {}
    best_model = ''
    best_score = 0
    best_model_name = ''
    best_params = None

    print('Tuning models')

    for model_name,model in models.items():
        print(f'Tuning model ---- {model_name}')
        model_bal = Pipeline([
            ('smote',SMOTE(random_state=42)),
            ('model',model)])
        parameter = parameter_grid[model_name]
        grid_search = GridSearchCV(estimator=model_bal,param_grid=parameter,cv=5,n_jobs=-1)# -1 dhan varum ana error so 1 ok va -1 na parallel procees 1 na sequential process
        grid_search.fit(X_train,y_train)


        current_best_score = grid_search.best_score_
        current_best_params = grid_search.best_params_
        current_best_model = grid_search.best_estimator_


        tuning_results[model_name] = {
            'best_model':current_best_model,
            'best_score': current_best_score,
            'best_params':current_best_params,

        }

        if current_best_score > best_score:
            best_score = current_best_score
            best_params = current_best_params
            best_model = current_best_model
            best_model_name = model_name
        print(f"{model_name} Completed")
    return {
        'best_model_name':best_model_name,
        'best_model':best_model,
        'best_score':best_score,
        'best_params':best_params,
        'tuning_score':tuning_results
    }