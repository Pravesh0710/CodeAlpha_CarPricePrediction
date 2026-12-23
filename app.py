
from flask import Flask, render_template, request, jsonify
import joblib
import pandas as pd
import os
from datetime import datetime

app = Flask(__name__)

# Load trained model
MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "car_price_model.pkl"
)

model = joblib.load(MODEL_PATH)

# Get exact model features
FEATURES = list(model.feature_names_in_)

# Extract vehicle names
car_names = sorted([
    feature.replace("Car_Name_", "", 1)
    for feature in FEATURES
    if feature.startswith("Car_Name_")
])


@app.route("/")
def home():
    return render_template("index.html", car_names=car_names)


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        print("Received data:", data)
        # Get values from frontend
        present_price = float(data["present_price"])
        driven_kms = float(data["kms_driven"])
        owner = int(data["owner"])
        year = int(data["year"])

        car_age = datetime.now().year - year

        car_name = data["car_name"]
        fuel_type = data["fuel_type"]
        selling_type = data["selling_type"]
        transmission = data["transmission"]

        # Create input DataFrame using model feature names
        input_data = pd.DataFrame(
            [[0] * len(FEATURES)],
            columns=FEATURES
        )

        # Numerical features
        input_data.loc[0, "Present_Price"] = present_price
        input_data.loc[0, "Driven_kms"] = driven_kms
        input_data.loc[0, "Owner"] = owner
        input_data.loc[0, "Car_Age"] = car_age

        # Encode vehicle
        car_column = "Car_Name_" + car_name
        if car_column in FEATURES:
            input_data.loc[0, car_column] = 1

        # Encode fuel type
        fuel_column = "Fuel_Type_" + fuel_type
        if fuel_column in FEATURES:
            input_data.loc[0, fuel_column] = 1

        # Encode seller type
        selling_column = "Selling_type_" + selling_type
        if selling_column in FEATURES:
            input_data.loc[0, selling_column] = 1

        # Encode transmission
        transmission_column = "Transmission_" + transmission
        if transmission_column in FEATURES:
            input_data.loc[0, transmission_column] = 1

        # Generate prediction
        prediction = model.predict(input_data)[0]

        return jsonify({
            "success": True,
            "predicted_price": round(float(prediction), 2)
        })
    
    

    except Exception as e:
        import traceback
        traceback.print_exc()

        return jsonify({
            "success": False,
            "error": str(e)
        }), 400


if __name__ == "__main__":
    app.run(debug=True)
