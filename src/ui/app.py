# pip install streamlit
import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/predict"

st.set_page_config(page_title='Employee Attrition Prediction System',
                   page_icon='🧑‍💼',
                   layout='wide')
st.title('🧑‍💼Employee Attrition Prediction System🧑‍💼')
st.write('Enter Employee Details and click predict button to check whether the employee is likely to leave or stay')

st.divider()
with st.form('Prediction form'):
    col1,col2 = st.columns(2)


    with col1:
        Age =st.number_input("Age",18,65,value=30)
        DailyRate = st.number_input("DailyRate",value=802)
        DistanceFromHome = st.number_input("DistanceFromHome",value=10)
        Education  = st.selectbox("Education",[1,2,3,4,5])
        EmployeeCount  = st.selectbox("EmployeeCount", [1])
        EmployeeNumber = st.number_input("EmployeeNumber",value=1024)
        EnvironmentSatisfaction  =st.selectbox('EnvironmentSatisfaction',[1,2,3,4])
        HourlyRate  = st.number_input("HourlyRate",value=75)
        JobInvolvement  =st.selectbox("JobInvolvement",[1,2,3,4,5])
        JobLevel  =st.selectbox("JobLevel",[1,2,3,4,5])
        JobSatisfaction  =st.selectbox("JobSatisfaction",[1,2,3,4])
        MonthlyIncome  =st.number_input("MonthlyIncome",value=5000)
        MonthlyRate  =st.number_input("MonthlyRate",value=20000)
        NumCompaniesWorked  =st.number_input("NumCompaniesWorked",value=6)
        PercentSalaryHike  =st.number_input("PercentSalaryHike",value=15)
        PerformanceRating  =st.selectbox("PerformanceRating",[1,2,3,4,5])
        RelationshipSatisfaction  =st.selectbox("RelationshipSatisfaction",[1,2,3,4])

    with col2:
        StandardHours = st.selectbox("StandardHours", [80])
        StockOptionLevel = st.selectbox("StockOptionLevel", [0, 1, 2, 3])
        TotalWorkingYears  =st.number_input("TotalWorkingYears",value=20)
        TrainingTimesLastYear  =st.number_input("TrainingTimesLastYear",value=3)
        WorkLifeBalance  =st.selectbox("WorkLifeBalance",[1,2,3,4])
        YearsAtCompany  =st.number_input("YearsAtCompany",value=20)
        YearsInCurrentRole  =st.number_input("YearsInCurrentRole",value=20)
        YearsSinceLastPromotion  =st.number_input("YearsSinceLastPromotion",value=10)
        YearsWithCurrManager  =st.number_input("YearsWithCurrManager",value=10)

        BusinessTravel =st.selectbox("BusinessTravel",['Travel_Rarely', 'Travel_Frequently', 'Non-Travel'])
        Department=st.selectbox("Department",['Sales', 'Research & Development', 'Human Resources'])
        EducationField=st.selectbox("EducationField",[   'Life Sciences',            'Other',          'Medical',
        'Marketing', 'Technical Degree',  'Human Resources'])
        Gender=st.selectbox("Gender",['Female', 'Male'])
        JobRole=st.selectbox("JobRole",[          'Sales Executive',        'Research Scientist',
        'Laboratory Technician',    'Manufacturing Director',
         'Healthcare Representative',                   'Manager',
         'Sales Representative',         'Research Director',
           'Human Resources'])
        MaritalStatus=st.selectbox("MaritalStatus",['Single', 'Married', 'Divorced'])
        OverTime=st.selectbox("OverTime",['Yes', 'No'])
        Over18=st.selectbox("Over18",["Y"])
    submit = st.form_submit_button("Prediction Attrition ")
if submit:
    employee = {
        'Age': Age,
        'DailyRate': DailyRate,
        'DistanceFromHome': DistanceFromHome,
        'Education': Education,
        'EmployeeCount': EmployeeCount,
        'EmployeeNumber':EmployeeNumber,
        'EnvironmentSatisfaction': EnvironmentSatisfaction,
        'HourlyRate':HourlyRate,
        'JobInvolvement': JobInvolvement,
        'JobLevel': JobLevel,
        'JobSatisfaction': JobSatisfaction,
        'MonthlyIncome': MonthlyIncome,
        'MonthlyRate':MonthlyRate,
        'NumCompaniesWorked': NumCompaniesWorked,
        'PercentSalaryHike': PercentSalaryHike,
        'PerformanceRating':PerformanceRating,
        'RelationshipSatisfaction':RelationshipSatisfaction,
        'StandardHours': StandardHours,
        'StockOptionLevel': StockOptionLevel,
        'TotalWorkingYears': TotalWorkingYears,
        'TrainingTimesLastYear': TrainingTimesLastYear,
        'WorkLifeBalance': WorkLifeBalance,
        'YearsAtCompany': YearsAtCompany,
        'YearsInCurrentRole':YearsInCurrentRole,
        'YearsSinceLastPromotion':YearsSinceLastPromotion,
        'YearsWithCurrManager': YearsWithCurrManager,
        'BusinessTravel': BusinessTravel,
        'Department': Department,
        'EducationField': EducationField,
        'Gender': Gender,
        'JobRole': JobRole,
        'MaritalStatus': MaritalStatus,
        'Over18': Over18,
        'OverTime': OverTime
    }
    try:
        response =requests.post(API_URL,json=employee)
        if response.status_code ==200:
            result =response.json()
            st.divider()
            if result["prediction"]==1:
                st.error(result["result"])
            else:
                st.success(result["result"])
            st.metric("Confidence",f"{result["confidence"]:.2f}%")

        else:
            st.error("Something went wrong")
            st.write(response.text)

    except:
        st.error("Unable to connect FastAPI server")
        st.info("Start the FastAPI UVIcorn server")

