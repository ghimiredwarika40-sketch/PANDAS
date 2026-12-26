import pandas as pd
#aggregrate functions reduces values into a single summary 
dataframe = pd.read_csv("csv.csv")
# print(dataframe.mean(numeric_only=True))
# print(dataframe.sum(numeric_only=True))
# print(dataframe.count())
#FOR SINGLE COLUMN ONLY
# print(dataframe["Student_ID"].mean())
group = dataframe.groupby("City")
print(group["Science_Marks"].mean())
