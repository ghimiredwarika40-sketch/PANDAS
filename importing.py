# import pandas as pd
# data = pd.read_csv("csv.csv")
# print(data.to_string())
import pandas as pd
datapair = {
    "Name" : ["Ram","Laksham","Sita"],
    "Gender" : ["M","M","F"]
}
dataframe = pd.DataFrame(datapair)
dataframe.to_csv("ramayana.csv",index=False)