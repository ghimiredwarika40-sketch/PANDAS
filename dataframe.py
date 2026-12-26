#2d tabular structure like name and roll no like that
import pandas as pd
data = {
    "Name" : ["Sajjan","Dwarika","Singh","Ghimire"],
    "Age" : [18,19,20,21]
}
dataframe = pd.DataFrame(data,index=['a','b','c','d'])
# print(dataframe.iloc[0])

#Add a new column
dataframe["City"] = ["Baglung","Odisha","Punjab",'Nepal']
# print("\n\n\n\n")
# print(dataframe)

# #Add a new value row new data
new_row = {
    "Name" : ["Ram","Laksham"],
    "Age" : [35,34],
    "City" : ["Bombay","Delhi"]
}

new_dataframe = pd.DataFrame(new_row,index=['e','f'])
dataframe = pd.concat([dataframe,new_dataframe])
print(dataframe)
