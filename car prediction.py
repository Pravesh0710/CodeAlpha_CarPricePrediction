import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


df=pd.read_csv("car data.csv")
print(df.head())

print("total Columns: \n",df.columns)
print("Null Values: ",df.isnull().sum())
print("Duplicated values",df.duplicated().sum())

print("Shape: ",df.shape)
print("Statistical info: \n",df.describe())
print("DataSet Information: \n",df.info())

duplicates = df[df.duplicated(keep=False)]
print(duplicates.sort_values(by='Car_Name'))

df.drop_duplicates(inplace=True)

print("After removing duplicates Dataset Shape:", df.shape)
print("Duplicate Count:", df.duplicated().sum())

plt.figure(figsize=(10,6))
sns.heatmap(
    df.select_dtypes(include="number").corr(),
    annot=True,
    cmap='coolwarm'
)

plt.title("Correlation heatmap")
plt.show()

df['Car_Age']=2026-df['Year']
print(df[["Car_Age",'Year']].head())
print(df[['Car_Age', 'Selling_Price']].corr())

plt.figure(figsize=(8, 5))
sns.scatterplot(
    data=df,
    x='Car_Age',
    y='Selling_Price'
)
plt.title('Car Age vs Selling Price')
plt.xlabel('Car Age')
plt.ylabel('Selling Price (Lakhs)')
plt.show()

print(df['Car_Name'].unique())
print(df['Fuel_Type'].unique())
print(df['Selling_type'].unique())
print(df['Transmission'].unique())

df.drop('Year', axis=1, inplace=True)
df = pd.get_dummies(
    df,
    columns=['Car_Name', 'Fuel_Type', 'Selling_type', 'Transmission'],
    drop_first=True,
    dtype=int
)

print(df.head())
print("New Shape:", df.shape)

X = df.drop('Selling_Price', axis=1)

y = df['Selling_Price']

print("Features Shape:", X.shape)
print("Target Shape:", y.shape)

X_train, X_test, y_train, y_test=train_test_split(X,y,test_size=0.2,random_state=42)
print("Training Data: ",X_train.shape)
print("Test Data: ",X_test.shape)

models = {
    "Linear Regression": LinearRegression(),
    "Decision Tree": DecisionTreeRegressor(random_state=42),
    "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42)
}

# Train models
for name, model in models.items():
    model.fit(X_train, y_train)
    print(f"{name} trained successfully")

results = []

for name, model in models.items():

    y_pred = model.predict(X_test)

    mae = mean_absolute_error(y_test, y_pred)
    mse = mean_squared_error(y_test, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(y_test, y_pred)

    results.append({
        "Model": name,
        "MAE": mae,
        "MSE": mse,
        "RMSE": rmse,
        "R2 Score": r2
    })

results_df = pd.DataFrame(results)

print(results_df.sort_values(by="R2 Score", ascending=False))

plt.figure(figsize=(9, 5))
sns.barplot(
    data=results_df,
    x="Model",
    y="R2 Score"
)

plt.title("Model Performance Comparison")
plt.ylabel("R2 Score")
plt.xlabel("Machine Learning Models")
plt.ylim(0, 1)
plt.show()

best_model_name = results_df.loc[
    results_df["R2 Score"].idxmax(), "Model"
]

best_model = models[best_model_name]

print("Best Model:", best_model_name)
joblib.dump(best_model, "car_price_model.pkl")
print("Model saved successfully!")