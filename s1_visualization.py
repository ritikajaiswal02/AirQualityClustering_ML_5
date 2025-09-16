#Visualizing the scatter points

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans

data = pd.read_csv("indian_city_pm25_data_50.csv")
#print(data)

features = data[["pm25"]]

model = KMeans(n_clusters=6,n_init="auto",random_state=1)
res = model.fit_predict(features)
data["clusters"] = res
#print(data)

#clusters
c0 = data[data.clusters==0]
c1 = data[data.clusters==1]
c2 = data[data.clusters==2]
c3 = data[data.clusters==3]
c4 = data[data.clusters==4]
c5 = data[data.clusters==5]

#centroids
#print(model.cluster_centers_)

#cluster plotting
plt.scatter(c0["pm25"],c0["city"],color="red",label="red->Unhealthy")
plt.scatter(c1["pm25"],c1["city"],color="green",label="green->Good")
plt.scatter(c2["pm25"],c2["city"],color="yellow",label="yellow->Hazardous")
plt.scatter(c3["pm25"],c3["city"],color="brown",label="brown->Moderate")
plt.scatter(c4["pm25"],c4["city"],color="purple",label="purple->Very Unhealthy")
plt.scatter(c5["pm25"],c5["city"],color="blue",label="blue->Unhealthy for Sensitive Groups")

plt.xlabel("PM2.5 Score")
plt.ylabel("City")
plt.legend(shadow=True,fontsize=9,loc="upper right")
plt.title("Clustering points based on PM2.5 levels")

plt.show()
