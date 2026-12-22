# Car Price Prediction

A Machine Learning project focused on predicting the selling price of used cars based on various features such as car age, present price, kilometers driven, fuel type, seller type, transmission, and ownership history.


## Project Overview

The objective of this project is to explore a used-car dataset, understand the factors affecting car prices, preprocess the data, and develop a machine learning model to predict the selling price of a used car.

This project is being developed as part of the **CodeAlpha Internship – Machine Learning**.

## Dataset Information

- **Dataset:** Car Data
- **Total Records:** 301 (299 after duplicate removal)
- **Original Features:** 9
- **Target Variable:** `Selling_Price`

### Dataset Features

| Feature | Description |
|---|---|
| Car_Name | Name of the car |
| Year | Manufacturing year |
| Selling_Price | Selling price of the car (target) |
| Present_Price | Current ex-showroom price |
| Driven_kms | Kilometers driven |
| Fuel_Type | Petrol, Diesel, or CNG |
| Selling_type | Dealer or Individual |
| Transmission | Manual or Automatic |
| Owner | Number of previous owners |

*Note: Price values are represented in lakhs in the commonly used version of this dataset.*

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Jupyter Notebook / VS Code

## Project Workflow

### 1. Data Exploration
- Loaded and inspected the dataset.
- Checked dataset dimensions and data types.
- Analyzed statistical summaries.
- Examined unique categorical values.

### 2. Data Cleaning
- Checked for missing values.
- Identified and removed duplicate records.
- Verified data consistency.

### 3. Exploratory Data Analysis (EDA)
- Analyzed numerical features.
- Studied correlations between variables.
- Created a correlation heatmap.
- Examined the relationship between car age and selling price.

### 4. Feature Engineering
- Created a new feature named `Car_Age` using the manufacturing year.
- Removed the original `Year` column after creating `Car_Age`.

### 5. Data Preprocessing
- Applied One-Hot Encoding to categorical features.
- Separated independent variables (X) and target variable (y).
- Prepared the dataset for machine learning.

## Current Progress

- [x] Dataset loading and inspection
- [x] Missing-value analysis
- [x] Duplicate detection and removal
- [x] Exploratory Data Analysis
- [x] Correlation analysis
- [x] Feature engineering
- [x] Categorical feature encoding
- [x] Feature and target separation
- [x] Train-test split
- [x] Machine learning model training
- [x] Model evaluation and comparison
- [x] Prediction on new data

## Upcoming Work

The next phase will focus on building and evaluating machine learning regression models, including:

- Linear Regression
- Random Forest Regressor

Models will be evaluated using:
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score

The best-performing model will be selected for predicting used-car selling prices.

## Project Structure

```text
CodeAlpha_CarPricePrediction/
│
├── car prediction.py
├── car data.csv
├── README.md
├── requirements.txt
└── .gitignore
```

## How to Run the Project

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/CodeAlpha_CarPricePrediction.git
```

**2. Navigate to the project directory**

```bash
cd CodeAlpha_CarPricePrediction
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Python script**

```bash
python "car prediction.py"
```

## Project Objective

To build a reliable regression model that estimates used-car selling prices and understand how different vehicle characteristics influence resale value.

---

**Status:** In Progress

**Developed by:** Pravesh Pacholi
