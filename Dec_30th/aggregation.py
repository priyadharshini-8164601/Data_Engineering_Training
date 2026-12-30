import pandas as pd

data = {
    "Name": ["Rahul", "Ahmed", "Priya", "Sneha",
             "Arjun", "Kiran", "Divya", "Rohan"],

    "Department": ["IT", "HR", "IT", "Finance",
                   "HR", "IT", "Finance", "HR"],

    "City": ["Hyderabad", "Mumbai", "Mumbai", "Hyderabad",
             "Hyderabad", "Mumbai", "Mumbai", "Mumbai"],

    "Salary": [50000, 40000, 70000, 60000,
               35000, 80000, 65000, 45000]
}

df = pd.DataFrame(data)

print(df)

print(df['Salary'].sum()) #445000

print(df['Salary'].mean()) # 55625.0

print(df['Salary'].max()) # 80000 

print(df['Salary'].min()) #35000

print(df['Salary'].count()) #8

print(df['Salary'].median()) #55000

res  =df.groupby("Department")["Salary"].sum()
print(res)

res  =df.groupby("Department")["Salary"].mean()
print(res)

res  =df.groupby("Department")["Salary"].size()
print(res)

res  =df.groupby("Department")["Salary"].max()
print(res)

res = df.groupby("Department")["Salary"].agg(
    ["sum","mean","max","min","count"]
)
print(res)

res = df.groupby("Department").agg(
    TotalSalary=("Salary","sum"),
    AverageSalary=("Salary","mean"),
    HighestSalary=("Salary","max"),
    EmployeeCount=("Name","count")
).reset_index()

res  =df.groupby("Department")["Salary"].sum().reset_index()
res = res[res["Salary"]>120000]
print(res)

df["DepartmentTotsl"] = df.groupby(
    "Department"
)["Salary"].transform("sum")

print(df)