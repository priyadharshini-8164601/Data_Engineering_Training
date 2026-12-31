# import pyarrow as pa

# arr = pa.array([10,20,30,40,50])
# print(arr)
# print(arr.type)

# import pyarrow as pa

# schema = pa.schema([
#     pa.field("EmployeeId", pa.int32(), nullable=False),
#     pa.field("Name", pa.string()),
#     pa.field("Salary", pa.float64())
# ])

# batch = pa.record_batch([
#     pa.array([101, 102, 103], type=pa.int32()),
#     pa.array(["Rahul", "Ahmed", "Priya"]),
#     pa.array([50000, 60000, 70000], type=pa.float64())
# ], schema=schema)

# batch2 = pa.record_batch([
#     pa.array([104, 105], type=pa.int32()),
#     pa.array(["Sneha", "Arjun"]),
#     pa.array([80000, 90000], type=pa.float64())
# ], schema=schema)

# table = pa.Table.from_batches([batch, batch2])

# print(table.num_rows)
# print(table.num_columns)

import pyarrow as pa
import pyarrow.parquet as pq

data = {
    "EmployeeId": [101, 102, 103, 104, 105],
    "Name": ["Rahul", "Ahmed", "Priya", "Sneha", "Arjun"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [50000, 40000, 70000, 60000, 35000]
}

table = pa.table(data)

print(table)

schema = pa.schema([
    pa.field("EmployeeId", pa.int32(), nullable=False),
    pa.field("Name", pa.string()),
    pa.field("Department", pa.string()),
    pa.field("Salary", pa.float64())
])

table = pa.table(data, schema=schema)

print(table.schema)

pq.write_table(table, "employees.parquet")

# result = pq.read_table(
#     "employees.parquet",
#     columns=["Name", "Salary"]
# )

# print(result.to_pandas())

result = pq.read_table(
    "employees.parquet",
    filters=[("Salary",">",50000)]
)

print(result.to_pandas())





