import pandas as pd

df1 = pd.DataFrame({
    "ID":[1,2,3],
    "Name":["A","B","C"]
})

df2 = pd.DataFrame({
    "ID":[1,2,3],
    "Marks":[80,90,85]
})

# Merge
merged = pd.merge(df1, df2, on="ID")
print(merged)

# Advanced Indexing
print(merged.loc[0:1, ["Name","Marks"]])
print(merged.iloc[0:2, 1:3])