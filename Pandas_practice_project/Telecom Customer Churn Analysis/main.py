import pandas as pd  

df   = pd.read_csv("telecom_customer_churn_advanced.csv",encoding="latin1")

"-------------- understanding the csv data -------------"   
print(df.head(10))
print()
print(df.tail(10))
print()
print(df.info())
print()
print(df.describe())
print()
print(df.columns)
print(df.shape)