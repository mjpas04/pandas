import pandas as pd

calories = {
    "Day 1": 2050,
    "Day 2": 2750,
    "Day 3": 2150,
    "Day 4": 1950
}

series = pd.Series(calories)

print(series.loc["Day 3"])

series.loc["Day 3"] += 500

print(series.loc["Day 3"])

print("Days under 2000")
print(series[series < 2000])
