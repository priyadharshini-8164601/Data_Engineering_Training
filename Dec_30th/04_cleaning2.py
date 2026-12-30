
import pandas as pd

data = {
    "Name": ["Rahul", "Ahmed", "Priya", "Sneha", "Arjun"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 40000, 70000, 60000, 35000],
    "Experience": [3, 2, 6, 5, 1]
}

df = pd.DataFrame(data)

# print(df)

# # Salary > 50000
# print(df[df['Salary']>50000])

# # IT employees
# print(df[df['Department']=="IT"])

# # AND 
# print(df[(df['Salary'] > 40000) & (df["Experience"]>3)])

# # OR
# print(df[(df["Department"] == "IT") | (df["Salary"]>55000)])

# print(df[df['Department'].isin(["IT","HR"])])

# print(df[df["Salary"].between(4000,60000)])

# print(df.query("Salary > 40000 and Experience >= 3"))

# print(df.sort_values("Salary"))

# print(df.sort_values("Salary",ascending = False))

# print(df.sort_values(
#     by = ["Department","Salary"],
#     ascending = [True,False]
# ))

# print(df.nlargest(3,"Salary"))

# print(df.nsmallest(3,"Salary"))

# df["AnnualSalary"] = df["Salary"] * 12

# df["Bonus"] = df["Salary"] * 0.10

# df["TotalSalary"] = df["Salary"] + df["Bonus"]

# print(df)

# def classify(exp):
#     if exp >= 5:
#         return "Senior"
#     elif exp >= 3:
#         return "Mid Level"
#     else:
#         return "Junior"

# df["Designation"] = df["Experience"].apply(classify)

# print(df)

# # Inline function
# df["Grade"] = df["Salary"].apply(
#     lambda x: "A" if x >= 60000 else "B"
# )

# print(df)

# departments = {
#     "IT": "Information Technology",
#     "HR": "Human Resources",
#     "Finance": "Finance and Accounts"
# }

# df["DepartmentName"] = df["Department"].map(departments)

# print(df[["Name", "Department", "DepartmentName"]])

managers = {
    "IT": "David",
    "HR": "Sarah",
    "Finance": "Michael"
}

df["Manager"] = df["Department"].map(managers)

print(df)


locations = {
    "IT": "Hyderabad",
    "HR": "Mumbai",
    "Finance": "Bangalore"
}

df["Location"] = df["Department"].map(locations)

print(df[["Name", "Department", "Manager", "Location"]])