# #series are more like one d data storing like one column
# import pandas as pd
# data = [10,11,12,13,14,15]
# series = pd.Series(data,index=['a','b','c','d','e','f'])
# # print(series)
# # print(series.loc['e'])
# # series.loc["e"] = 1000 #for key location
# # print(series.loc["e"])
# # print(series.iloc[5]) #for normal integar location
# # for filtering
# print(series[series >= 14])
import pandas as pd
data = {
    "Name" : ["Ram","Laksham"],
    "Age" : [81,76],
    "Job" : ["God1","God2"]
}
series = pd.DataFrame(data)
print(series)