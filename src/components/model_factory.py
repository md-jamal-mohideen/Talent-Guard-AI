from sklearn.ensemble import (RandomForestClassifier,
                              AdaBoostClassifier,
                              GradientBoostingClassifier)
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB

def load_model():
    model={
        "logistic regression" : LogisticRegression(random_state=42),
        "Decision Tree": DecisionTreeClassifier(random_state=42),
        "knn":KNeighborsClassifier(n_neighbors=5),
        "GaussianNB":GaussianNB(),
        "RandomForestClassifier":RandomForestClassifier(random_state=42),
        "AdaBoostClassifier":AdaBoostClassifier(),
        "GradientBoostingClassifier":GradientBoostingClassifier()
        }
    return model

def main():
    print("This is model factory")
    mod=load_model()
    for model_name,model in mod.items():
        print("Model Name :",model_name,"\nModel :",model)

if __name__=="__main__":
    main()