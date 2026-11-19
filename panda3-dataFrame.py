import pandas as pd

"""
tabular DS with rows and columns
2D
"""

data = {
    "Name": ["Marie", "Jade", "Perly"],
    "Age": [20,21,22]
}

df = pd.DataFrame(data, index= ["Person 1", "Person 2", "Person 3"])

print(df)

print()
print("All data for person 2")
print(df.loc["Person 3"])
#iloc to get by index position number

#reached 17.33
