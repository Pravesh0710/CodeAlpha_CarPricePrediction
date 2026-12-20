import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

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