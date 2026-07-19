# 🍽 Restaurant Rating Prediction using Machine Learning

## 📌 Project Overview

Restaurant Rating Prediction is a Machine Learning project that predicts the rating of a restaurant based on various features such as average cost, customer votes, online delivery availability, table booking facility, price range, city, and cuisine. The project aims to help restaurant owners and food delivery platforms understand the factors influencing customer ratings and make data-driven business decisions.

---

# 🎯 Objective

The primary objective of this project is to develop a Machine Learning model that accurately predicts restaurant ratings using historical restaurant data.

The project focuses on:

- Data preprocessing and cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Model Building
- Model Evaluation
- Cross Validation
- Hyperparameter Tuning
- Interactive Web Application using Streamlit

---

# 📂 Dataset Information

The dataset contains restaurant-related information such as:

- Restaurant Name
- City
- Cuisine
- Average Cost for Two
- Price Range
- Number of Votes
- Online Delivery
- Table Booking
- Aggregate Rating (Target Variable)

---

# 🛠 Technologies Used

## Programming Language

- Python

## Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Pickle
- Streamlit

---

# 📊 Exploratory Data Analysis (EDA)

The following analyses were performed:

- Dataset overview
- Missing value analysis
- Duplicate value checking
- Statistical summary
- Distribution plots
- Correlation analysis
- Feature relationship analysis
- Rating distribution
- Price range analysis
- Customer voting analysis

---

# ⚙ Data Preprocessing

The dataset was prepared using the following techniques:

- Handling missing values
- Removing duplicates
- Feature selection
- Label Encoding
- Train-Test Split
- Data Transformation

---

# 🤖 Machine Learning Algorithms Used

The following regression models were implemented and compared:

- Linear Regression
- Decision Tree Regressor
- Random Forest Regressor

---

# 📈 Model Evaluation Metrics

The models were evaluated using:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score (Coefficient of Determination)

---

# 🔄 Cross Validation

To improve model reliability and reduce overfitting, **5-Fold Cross Validation** was applied.

### Why Cross Validation?

- Improves model reliability
- Reduces overfitting
- Provides better performance estimation
- Uses multiple train-test combinations

---

# 🎯 Hyperparameter Tuning

RandomizedSearchCV was used to optimize the Random Forest model.

The tuning process helped identify the best combination of parameters for improved generalization.

Parameters tuned include:

- n_estimators
- max_depth
- min_samples_split
- min_samples_leaf
- max_features

---

# 🏆 Final Model

After comparing all models, the **Random Forest Regressor** was selected as the final model due to its superior predictive performance.

---

# 🚀 Streamlit Web Application

A user-friendly Streamlit web application was developed to allow users to predict restaurant ratings by entering restaurant details.

### Features

- Interactive User Interface
- Real-Time Rating Prediction
- Easy Input Form
- Responsive Dashboard
- Instant Prediction Output

---

# 📊 Workflow

```
Dataset
     │
     ▼
Data Cleaning
     │
     ▼
Exploratory Data Analysis
     │
     ▼
Feature Engineering
     │
     ▼
Train-Test Split
     │
     ▼
Model Training
     │
     ▼
Model Evaluation
     │
     ▼
Cross Validation
     │
     ▼
Hyperparameter Tuning
     │
     ▼
Model Saving (.pkl)
     │
     ▼
Streamlit Application
```

---

# 💡 Business Benefits

This project provides several business advantages:

- Helps restaurant owners understand factors affecting ratings.
- Supports data-driven pricing decisions.
- Assists food delivery platforms in recommending restaurants.
- Helps identify high-performing restaurant categories.
- Improves customer satisfaction analysis.
- Supports business expansion strategies.

---

# 📚 Key Learnings

During this project, the following concepts were learned:

- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Engineering
- Data Visualization
- Regression Algorithms
- Model Evaluation
- Cross Validation
- Hyperparameter Tuning
- Model Serialization using Pickle
- Building Interactive Web Applications using Streamlit

---

# ⚠ Limitations

- Prediction quality depends on the dataset.
- Limited geographical coverage.
- Does not consider customer reviews or sentiments.
- External factors such as seasonal trends are not included.
- Real-time restaurant data is not used.

---

# 🔮 Future Scope

Future improvements can include:

- Deep Learning models
- XGBoost and LightGBM
- Customer Review Sentiment Analysis
- Real-Time API Integration
- Restaurant Recommendation System
- Interactive Power BI Dashboard
- Cloud Deployment
- Mobile Application
- Location-Based Prediction
- Multi-Language Support

---

# 📁 Project Structure

```
Restaurant-Rating-Prediction/

│── app.py
│── restaurant_rating_model.pkl
│── dataset.csv
│── requirements.txt
│── README.md
│── Restaurant_Rating_Prediction.ipynb
```

---

# ▶ How to Run the Project

### Clone the Repository

```bash
git clone <your-github-repository-link>
```

### Install Required Libraries

```bash
pip install -r requirements.txt
```

### Run the Streamlit Application

```bash
streamlit run app.py
```

---

# 📸 Project Screenshots

# 📸 Project Screenshots

## 🏠 Home Page


## ⭐ Prediction Result

![Prediction Result](prediction_result1.png)


![Prediction Result](prediction_result2.png)

---

## 📖 About Project

![About Project](about_project.png)

---

## 💼 Business Benefits

![Business Benefits](business_benefits.png)

---

**Hemangi Mistari**

B.Tech Electronics & Telecommunication Engineering

Data Analyst | Machine Learning Enthusiast | Python Developer
Email : hemangimistari187@gmail.com
[Linkedin](https://www.linkedin.com/in/hemangi-m-465621270/)
---

# ⭐ Conclusion

This project demonstrates a complete end-to-end Machine Learning workflow, from data preprocessing and exploratory analysis to model development, evaluation, deployment, and user interaction through a Streamlit web application. The Random Forest Regressor achieved strong predictive performance and provides a practical solution for estimating restaurant ratings. The project also highlights how machine learning can support business decision-making in the restaurant industry by delivering actionable insights from data.