import pandas as pd

employees = pd.DataFrame({
    "EmployeeId": [1, 2, 3, 4, 5],
    "Name": ["Rahul", "Ahmed", "Priya", "Sneha", "Arjun"],
    "DeptId": [101, 102, 101, 103, 105]
})

departments = pd.DataFrame({
    "DeptId": [101, 102, 103, 104],
    "Department": ["IT", "HR", "Finance", "Marketing"]
})

# print(employees)
# print(departments)

# result = pd.merge(
#     employees,
#     departments,
#     on = 'DeptId',
#     how='inner'
# )

# print(result)

# result = pd.merge(
#     employees,
#     departments,
#     on = 'DeptId',
#     how='left'
# )

# print(result)

# result = pd.merge(
#     employees,
#     departments,
#     on = 'DeptId',
#     how='right'
# )

# print(result)

# result = pd.merge(
#     employees,
#     departments,
#     on = 'DeptId',
#     how='outer'
# )

# print(result)

# result = pd.merge(
#     employees,
#     departments,
#     how='cross'
# )

# print(result)

# result = pd.merge(
#     employees,
#     departments,
#     on="DeptId",
#     how="outer",
#     indicator=True
# )

# print(result)

# #Employees without dept
# print(result[result["_merge"] == "left_only"])

# # Department without Employee
# print(result[result["_merge"] == "right_only"])

# print(result[result["_merge"] == "both"])

batch1 = pd.DataFrame({
    "Id": [1, 2],
    "Name": ["Rahul", "Ahmed"]
})

batch2 = pd.DataFrame({
    "Id": [3, 4],
    "Name": ["Priya", "Sneha"]
})

result = pd.concat(
    [batch1, batch2],
    ignore_index=True
)

print(result)