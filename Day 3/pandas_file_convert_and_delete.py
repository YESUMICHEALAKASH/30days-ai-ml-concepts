#python -m pip install openpyxl


# a file convert one form(.csv) to annther form(.xlsx)
import pandas as pd
df = pd.read_csv("Students Social Media Addiction.csv")
df.to_excel("ok.xlsx",index=False)

# a file convert one form(.xlsx) to annther form(.csv)
import pandas as pd
df = pd.read_excel("ok.xlsx")
df.to_csv("out.csv",index=False)

# remove the file (or) delete file
import os
os.path.exists("output.csv")
os.remove("output.csv")

