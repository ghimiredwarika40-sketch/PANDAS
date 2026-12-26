import pandas as pd
data = pd.read_csv("csv.csv",index_col="Name")
# print(data)
# print(data[["Student_ID","City"]].to_string())    
# print(data.iloc[7]) either this or
print(data.loc["Student_7",["Age","Attendance_Percent"]])