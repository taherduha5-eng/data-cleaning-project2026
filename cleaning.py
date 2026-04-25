import pandas as pd
import numpy as np

data = {
    "Name": ["Ali", "Sara", "Omar", "Ali", "Mona", "Sara", "Youssef", "Laila"],
    "Age": [20, 22, np.nan, 20, 25, 22, 30, np.nan],
    "Score": [85, 90, 78, 85, np.nan, 90, 88, 92]
}

df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[1,4]]], ignore_index=True)


df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Score"] = df["Score"].fillna(df["Score"].mean())

# حذف التكرار
df = df.drop_duplicates()

print(df)