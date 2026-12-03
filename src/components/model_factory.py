from sklearn.ensemble import (RandomForestClassifier,
                            AdaBoostClassifier,GradientBoostingClassifier)
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import  KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB


def get_model():
    models = {

       'Logistic Regression':LogisticRegression(random_state=42,
                                                max_iter=1000),

       'Random-forest-classifier': RandomForestClassifier(random_state=42,),
       'Adaboostclassifier':AdaBoostClassifier(random_state=42),
       'Gradientboosting':GradientBoostingClassifier(random_state=42),
       'DecisionTreeClassifier':DecisionTreeClassifier(random_state=42),
       'K_neighbors':KNeighborsClassifier(n_neighbors=5),
       'GaussianNB':GaussianNB()
    }

    return models


def get_main():
    model = get_model()
    print('Available models:')
    for model_name in model:
        print(model_name)


if __name__=='__main__':
       main()


