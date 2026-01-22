import pandas as pd
from sklearn.linear_model import LinearRegression
import pickle

df=pd.read_csv(r"C:\Users\sujay\Downloads\advertising_sales_data.csv")
print("\n",df)

X=df[["TV", "Radio", "Newspaper"]]
Y=df["Sales"]

model =LinearRegression()
model.fit(X,Y)

pickle.dump(model, open("ad_budget_trained_model.pkl","wb"))

#Y_pred=model.predict([[230,40,70]])
#print("\n Y Pred",Y_pred[0])



