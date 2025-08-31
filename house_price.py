import numpy
import matplotlib.pyplot as plt
import pandas as pd
from sklearn import linear_model
file=r"E:\ML_ALGO.py\prediction.csv"
df=pd.read_csv(file)
model=linear_model.LinearRegression()
x=df["area"].to_numpy().reshape(-1,1)
y=df["prices"]
p=plt.scatter(df["area"],df["prices"],color="blue",marker="*")
plt.xlabel("prices")
plt.ylabel("area")
plt.show()
model.fit(x,y)
n="yes"
m=0
while n=="yes":
    i=int(input("enter the sqrt:"))
    m=model.predict([[i]]).item()
    new_row={"area":i,"prices":m}
    df=pd.concat([df,pd.DataFrame([new_row])],ignore_index=True)
    n=input("Do you want to continue...(yes/no)")
print(df)
