import pandas as pd

"""
Series
1 D labelled array

"""

data = [100.1,102.2,103.3, 203, 340]

#call constructor
series = pd.Series(data, index = ["a","b","c", "d", "e"])

print(series)

#assessing a specific value
#use loc (location) property
print()
print("At label B:")
print(series.loc["b"])

print()
print("Changing value of c 103.3 => 200")
series.loc["c"] = 200
print(series)

print()
#locate by integer position for index
print("Value at position 0")
print(series.iloc[0]) #first value

#return values greater than 200
print()
print("Value greater than 200")
print(series[series > 200])