import joblib
import pandas as pd
from src.config.paths import MODEL_PATH

def model_name(name):
    mod_name = name+'.pkl'
    return mod_name
class pred_prob:
    def __init__(self,mod_name="Gradientboosting.pkl"):
        self.model = joblib.load(MODEL_PATH/mod_name)
        self.preprocess = joblib.load(MODEL_PATH/'preprocessor.pkl')
    def predict(self,emp_data:pd.DataFrame):
        transformed_data = self.preprocess.transform(emp_data)
        prediction = self.model.predict(transformed_data)[0]
        probability = self.model.predict_proba(transformed_data)[0]
        return prediction,probability
def main_pred(best_mod_name):
    emp_data= {


        # Numerical Features
        'Age': 35,
        'DailyRate': 1100,
        'DistanceFromHome': 2,
        'Education': 4,
        'EmployeeCount': 1,
        'EmployeeNumber': 2,
        'EnvironmentSatisfaction': 4,
        'HourlyRate': 85,
        'JobInvolvement': 4,
        'JobLevel': 3,
        'JobSatisfaction': 4,
        'MonthlyIncome': 8000,
        'MonthlyRate': 18000,
        'NumCompaniesWorked': 2,
        'PercentSalaryHike': 20,
        'PerformanceRating': 4,
        'RelationshipSatisfaction': 4,
        'StandardHours': 80,
        'StockOptionLevel': 3,
        'TotalWorkingYears': 12,
        'TrainingTimesLastYear': 3,
        'WorkLifeBalance': 4,
        'YearsAtCompany': 8,
        'YearsInCurrentRole': 5,
        'YearsSinceLastPromotion': 2,
        'YearsWithCurrManager': 6,

        # Categorical Features
        'BusinessTravel': 'Travel_Rarely',
        'Department': 'Research & Development',
        'EducationField': 'Medical',
        'Gender': 'Male',
        'JobRole': 'Research Scientist',
        'MaritalStatus': 'Married',
        'Over18': 'Y',
        'OverTime': 'No'


    }
    mod_name = model_name(best_mod_name)
    pipe = pred_prob(mod_name)
    prediction,probability = pipe.predict(pd.DataFrame([emp_data]))
    if prediction == 0 :
        print("Employee likly to Leave ")
        print('Probability:',probability[0]*100)
    else:
          print("Employee likly to Stay")
          print(f'Probability,{probability[1]*100:.2f}%')



