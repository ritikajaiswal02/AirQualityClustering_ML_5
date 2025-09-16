#Model creation

import pandas as pd
from sklearn.cluster import KMeans
from pickle import dump

data = pd.read_csv("indian_city_pm25_data_50.csv")

print(data.isnull().sum())

feature = data[["pm25"]]

model = KMeans(n_clusters=6,n_init="auto",random_state=1)
res = model.fit_predict(feature)
data["clusters"] = res

f = open("KMmodel.pkl","wb")
dump(model,f)
f.close()

print("Model saved")