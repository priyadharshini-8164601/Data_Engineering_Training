import pandas as pd

# marks = pd.Series([85,90,75,95],
#     index=["Rahul", "Ahmed", "Priya", "Sneha"]
# )

# print(marks)

# print(marks["Ahmed"])


data = {
    "ProductId":[1,2,3,4,5],
    "ProductName": [
        "Laptop",
        "Mouse",
        "Keyboard",
        "Monitor",
        "Headphones"
    ],
    "Price":[65000,800,1500,12000,2500],
    "Stock": [10, 50, 25, 15, 30]
}

df = pd.DataFrame(data)

print(df)

# print(df.head(2))

# print(df.tail(2))

# print(df.shape)

# print(df.columns)

# print(df.dtypes)

# print(df.info())

# print(df.describe())

print(df['ProductName'])

print(df[['ProductName','Price']])
      
print(df.iloc[0])

print(df.iloc[0:3])

print(df.loc[0])

print(df.loc[0:3,['ProductName','Price']])

# Bronze -- Raw data -- excel sheets, csv files, txt files, json
# Silver -- ETL -- Extract transform Load --
# Gold -- Genrate reports