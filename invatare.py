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