import pandas as pd

# 1. Imagine this is a messy spreadsheet from a company
data = {
    'Employee': ['Natnael', 'John', 'Abebe', 'Sara'],
    'Salary_QAR': [4500, 3800, 5000, 4200]
}

# 2. Turn it into a professional Table (DataFrame)
df = pd.DataFrame(data)

# 3. Automation: Calculate the total and average instantly
print("--- Company Salary Report ---")
print(df)
print("\nTotal Monthly Payout:", df['Salary_QAR'].sum(), "QAR")
print("Average Salary:", df['Salary_QAR'].mean(), "QAR")

