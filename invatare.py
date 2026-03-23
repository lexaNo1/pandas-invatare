import pandas as pd
date ={
    "Nume": ["Ana", "Ion", "Maria"],
    "Varsta": [25, 30, 28],
    "Salariu": [3000, 4500, 3800]
}

df = pd.DataFrame(date)
print(df["Nume"])
print(df["Salariu"])
print(df["Salariu"].mean())
print(df["Salariu"].max())
print(df["Salariu"].min())
print(df["Salariu"].sum())
print(df[df["Varsta"] > 26])

df2 = pd.read_csv("angajati.csv")
print(df2)
print(df2[df2["Departament"] == "IT"])
#print((df2.groupby("Departament")).mean())
print(df2.groupby("Departament")["Salariu"].mean())
print(df2.groupby("Departament").count())
print(df2.groupby("Departament")["Nume"].count())
print(df2)
print(df2.isna())
print(df2.dropna())
print(df2.fillna("lipsa"))
print(df2["Salariu"].fillna(df2["Salariu"].mean()))

import pandas as pd

df = pd.DataFrame({
    "nume": ["Ana", "Bogdan", "Carla", "Dan", "Elena"],
    "oras": ["Bucuresti", "Cluj", "Bucuresti", "Iasi", "Cluj"],
    "varsta": [25, 30, 22, 35, 28]
})
print(df)
print(df["oras"].value_counts())
print(df.sort_values("varsta"))
print(df.sort_values("varsta", ascending=False))

df2 = pd.DataFrame({
    "oras": ["Bucuresti", "Cluj", "Iasi"],
    "tara": ["Romania", "Romania", "Romania"]
})

print(pd.merge(df, df2, on="oras"))