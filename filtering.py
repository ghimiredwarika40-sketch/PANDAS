import pandas as pd
dataframe = pd.read_csv("csv.csv")
# print(dataframe["Student_ID" > 1005])
agedData = dataframe[(dataframe["Age"] >= 20) & (dataframe["Math_Marks"] >= 60)]
print(agedData)