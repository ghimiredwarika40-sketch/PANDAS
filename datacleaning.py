import pandas as pd
dataframe = pd.read_csv("csv.csv")
#drop irrelevant columns
# print(dataframe)
# dataframe = dataframe.drop(columns=["Attendance_Percent","English_Marks"])
# print(dataframe)
# print(dataframe)
#handling missing datas
# dataframe = dataframe.dropna(subset=["Science_Marks"])
print(dataframe)
#filling missing values
print("\n\n\n")
# dataframe = dataframe.fillna({"Math_Marks" : "LOLA" , "Science_Marks" : "LOLB" , "English_Marks" : "SHASHI THAROOR"})
# print(dataframe)
#handling inconsistent datas
# dataframe["City"] = dataframe["City"].replace({"Kathmandu" : "K" , "Butwal" : "B", "Lalitpur" : "L", "Biratnagar" : "B"})
# print(dataframe)
#Standarize text
# dataframe["City"] = dataframe["City"].str.lower();
# print(dataframe)
#change datatypes
# dataframe["City"] = dataframe["City"].astype(bool);
#remove duplicate entries
dataframe = dataframe.drop_duplicates()
print(dataframe)