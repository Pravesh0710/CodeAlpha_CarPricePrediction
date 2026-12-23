import joblib

model = joblib.load("car_price_model.pkl")

print("Model feature names:")
for feature in model.feature_names_in_:
    print(repr(feature))

print("\nDoes Present_Price exist?")
print("Present_Price" in model.feature_names_in_)
print("Present_price" in model.feature_names_in_)