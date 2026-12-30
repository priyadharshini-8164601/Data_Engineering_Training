import pandas as pd

data = {
    "Name": ["Rahul", "Ahmed", "Priya", "Sneha", "Rahul", "Arjun"],
    "Age": [22, None, 24, 23, 22, 25],
    "Marks": [85, 90, None, 95, 85, 80],
    "City": [" hyderabad ", "MUMBAI", "chennai",
             None, " hyderabad ", "pune"]
}

df = pd.DataFrame(data)

print(df)

print(df.isnull())

print(df.isnull().sum())

print(df[df.isnull().any(axis=1)])

df['Age'] = df['Age'].fillna(25)

df['Marks']  =df['Marks'].fillna(0)

df['City']  =df['City'].fillna("Unknown")

print(df)

df['Marks'] = df['Marks'].fillna(df['Marks'].mean())
print(df)

df['Age'] = df['Age'].fillna(df['Age'].median())
print(df)

df['City'] = df['City'].fillna(df['City'].mode()[0])
print(df)

# Remove the missing values row
res = df.dropna()
print(res)

res  =df.dropna(subset=['Marks'])
print(res)

res  =df.dropna(how = 'all')
print(res)

res  =df.dropna(axis=1)
print(res)

print(df.duplicated()) #identify the duplicate

print(df.duplicated().sum())

print(df[df.duplicated()]) #display duplicate records

df  =df.drop_duplicates()
print(df)

df  =df.drop_duplicates(subset=['Name'])

df  =df.drop_duplicates(keep = False)
print(df)

print(df.dtypes)

df['Age'] = df['Age'].fillna(0).astype(int)

df['Marks'] = df['Marks'].astype(float)

df['Name'] = df['Name'].astype("string")

df['City']  =df['City'].str.strip()

df['City']  =df['City'].str.rstrip()

print(df)

df['City'] = df['City'].str.lower()

df['City'] = df['City'].str.title()

df['City'] = df['City'].str.strip().str.upper()

df['City'] = df['City'].replace({
    "HYD":"HYDERABAD",
    "BLR":"BANGALORE",
    "BOM":"MUMBAI"
})

print(df)

