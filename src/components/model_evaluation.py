import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import (accuracy_score,
                             precision_score,
                             recall_score,
                             f1_score,
                             roc_auc_score,
                             classification_report,
                             confusion_matrix, roc_curve, ConfusionMatrixDisplay)

def calculate_metrics(model,X_test,y_test):
    y_pred = model.predict(X_test)
    proba = model.predict_proba(X_test)[:,1]

    metrics = {
            'Accuracy':accuracy_score(y_test,y_pred),
            'Precision':precision_score(y_test,y_pred,zero_division=0),
            'Recall':recall_score(y_test,y_pred,zero_division=0),
            'F1 score':f1_score(y_test,y_pred,zero_division=0),
             'ROC AUC':roc_auc_score(y_test,proba)
        }

    return (y_pred,proba,metrics)

def display_metrics(metrics):
    for metric_name,value in metrics.items():
        print(f'{metric_name}:{value:.2f}')

def classification_reports(y_test,y_pred)   :
    reports = classification_report(y_test,y_pred,target_names=['No Attrition','Attrition'],zero_division=0)

    print(reports)

def display_confusion_metrics(y_test,y_pred):
    cm = confusion_matrix(y_test,y_pred)
    print(cm)
    display_cm = ConfusionMatrixDisplay(confusion_matrix=cm,display_labels=['No Attrition','Attrition'],)


    display_cm.plot()
    plt.title('Confusion Matrix')
    plt.tight_layout()
    # plt.show() # error varuthu i comment panitan error varalana use paniko da


def display_roc_curve(y_test,proba,roc_auc):
    false_positive_rate,true_positive_rate,_ =roc_curve(y_test,proba)
    plt.figure(figsize=(10,10))
    plt.plot(false_positive_rate,true_positive_rate,label=f'ROC-AUC={roc_auc:.2f}')
    plt.plot([0,1],[0,1],ls='--',label='Random classifier')
    plt.legend()
    plt.tight_layout()
    # plt.show() # error varuthu i comment panitan error varalana use paniko da

def evaluate_model(model,
                   model_name,
                   X_test,
                   y_test):
    print(f'model:{model_name}')
    (y_pred,proba,metrics) = calculate_metrics(model,X_test,y_test)
    display_metrics(metrics)
    classification_reports(y_test,y_pred)
    display_confusion_metrics(y_test,y_pred)
    display_roc_curve(y_test,proba,metrics['ROC AUC'])

    return  metrics