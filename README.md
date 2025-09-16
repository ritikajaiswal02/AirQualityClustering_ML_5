# 🌍💨 Air Quality Prediction and Categorization using PM2.5 Levels  

This project analyzes **PM2.5 pollution data** of Indian cities and categorizes air quality into six levels using **KMeans Clustering**. A **Flask web app** lets users input a PM2.5 value and instantly see the air quality category.  

## 🚀 Project Overview  
- **KMeans Clustering** applied to PM2.5 levels of Indian cities  
- Categorization into 6 air quality levels: *Good, Moderate, Unhealthy for Sensitive Groups, Unhealthy, Very Unhealthy, Hazardous*  
- **Flask web app** for real-time predictions  
- Data cleaning, clustering, and visualization  
- Model saved using Pickle and deployed on PythonAnywhere  

## 🗂️ Dataset  
- Indian cities with PM2.5 concentration levels  
- Single feature used for clustering: `pm25`  

## 🛠️ Tech Stack  
- **Python** (Pandas, Scikit-learn, Matplotlib, Pickle)  
- **Flask** (backend)  
- **HTML/CSS** (frontend)  
- **PythonAnywhere** (deployment)  

## 📝 Project Structure  
```
│
├── s1_visualization/               # Step 1: Data Visualization (PM2.5 levels across cities)
│   └── s1_visualization.py         # Script to visualize PM2.5 data distribution & patterns
│
├── kmeansmodel/                    # Step 2: Model Training
│   └── kmeansmodel.py              # Trains & saves the KMeans model as KMmodel.pkl
│
├── model/                          # Step 3: Flask Web Deployment
│   ├── app.py                      # Flask app entry point for user predictions
│   ├── templates/                  # HTML templates (user interface)
│   │   └── home.html               # Front-end page for PM2.5 input & output category
│   └── KMmodel.pkl                 # Final saved KMeans model
│
├── requirements.txt                # Dependencies (pandas, scikit-learn, matplotlib, flask)
├── indian_city_pm25_data_50.csv    # Dataset: Indian cities with PM2.5 levels
├── visualization.png               # Image of PM2.5 clustering visualization
└── README.md                       # Project documentation
 
```

## 📷 Visualization  
![Visualization](./visualization.png)  

## 📂 Presentation  
[Click here to view the presentation](./ML_Task4.pptx)  
 

## 📚 Key Learnings  
- Handling **unsupervised data** with clustering  
- Interpreting **cluster centers (centroids)**  
- Mapping clusters to **real-world categories**  
- Saving & deploying ML models  

## 🤝 Acknowledgment  
This project was a great opportunity to deepen my understanding of machine learning and deployment. I’m grateful for the chance to apply unsupervised learning techniques to real-world data, build a working web application, and improve my skills in data analysis, visualization, and model deployment.
