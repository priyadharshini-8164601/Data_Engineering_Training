import pandas as pd
import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq
import os

rng = np.random.default_rng(42)

df = pd.DataFrame({
    "EmployeeId": np.arange(1, 1000001),
    "Department": rng.choice(
        ["IT", "HR", "Finance", "Sales"],
        1000000
    ),
    "Salary": rng.integers(30000, 100000, 1000000)
})

table = pa.Table.from_pandas(df, preserve_index=False)

# df.to_csv("employees.csv", index=False)

# pq.write_table(table, "none.parquet", compression=None)
# pq.write_table(table, "snappy.parquet", compression="snappy")
# pq.write_table(table, "gzip.parquet", compression="gzip")
# pq.write_table(table, "zstd.parquet", compression="zstd")

# files = [
#     "employees.csv",
#     "none.parquet",
#     "snappy.parquet",
#     "gzip.parquet",
#     "zstd.parquet"
# ]

# for file in files:
#     size = os.path.getsize(file) / (1024 * 1024)
#     print(file, round(size, 2), "MiB")

pq.write_to_dataset(
    table,
    root_path="employees_dataset",
    partition_cols=["Department"],
    compression="snappy",
    basename_template="part-{i}.parquet"
)

