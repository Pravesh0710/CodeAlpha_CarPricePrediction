# Car Price Prediction System

A Machine Learning-based web application that predicts the estimated resale value of a used car based on its specifications and usage details.

The system uses a trained regression model and a Flask-based web interface to provide quick and convenient car price predictions.

## Features

- **Car Price Prediction:** Estimates the resale value of a used car.
- **User-Friendly Interface:** Simple web interface for entering car details.
- **Machine Learning Integration:** Uses a trained regression model for predictions.
- **Car Details Input:** Accepts information such as present price, kilometers driven, ownership history, car name, and manufacturing year.
- **Flask Backend:** Connects the frontend with the machine learning model.
- **Real-Time Results:** Displays the predicted resale price based on user input.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Flask | Web application backend |
| Pandas | Data manipulation |
| NumPy | Numerical computations |
| Scikit-learn | Machine Learning |
| HTML | Webpage structure |
| CSS | User interface styling |
| JavaScript | Frontend interactions |
| Pickle / Joblib | Model serialization |

## Machine Learning Workflow

1. **Data Collection:** Load the used car dataset.
2. **Data Preprocessing:** Clean and prepare the dataset.
3. **Feature Engineering:** Process car names and other categorical features.
4. **Model Training:** Train a regression model using historical car data.
5. **Model Serialization:** Save the trained model for future predictions.
6. **Web Integration:** Integrate the model with Flask.
7. **Prediction:** Accept user inputs and display the estimated resale value.

## Input Features

- Car Name
- Present Price
- Kilometers Driven
- Number of Previous Owners
- Car Manufacturing Year

## Project Structure

```text
CarPricePrediction/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   └── js/
│
├── model/
│   └── trained_model.pkl
│
├── dataset/
│   └── car_data.csv
│
├── requirements.txt
└── README.md
```

*Adjust the structure above to match your actual repository.*

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Pravesh0710/CarPricePrediction.git
```

### 2. Navigate to the Project Directory

```bash
cd CarPricePrediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Flask Application

```bash
python app.py
```

### 5. Open in Your Browser

```text
http://127.0.0.1:5000/
```

## Project Objective

The objective of this project is to apply machine learning techniques to estimate used car resale prices and demonstrate the practical integration of a trained regression model into a web application.

## Future Improvements

- Compare multiple regression algorithms.
- Improve prediction accuracy through hyperparameter tuning.
- Add interactive data visualizations.
- Deploy the application online.
- Enhance the user interface and user experience.

## Author

**Pravesh Pacholi**

- GitHub: [Pravesh0710](https://github.com/Pravesh0710)

---

If you find this project interesting, consider giving it a star.
