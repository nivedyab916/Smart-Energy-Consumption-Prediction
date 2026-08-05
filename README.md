# Smart Energy Consumption Prediction

## Overview
A Machine Learning web application that predicts household energy consumption using environmental conditions.

## 🌐 Live Demo

🚀 **Deployed Application:**  
https://smart-energy-consumption-prediction-pfjp.onrender.com/

## Features
- Predict energy consumption
- Random Forest Regression model
- Flask web application
- Interactive user interface
- Energy-saving recommendations
- Performance evaluation metrics
- Graph visualization

## Technologies Used
- Python
- Flask
- Scikit-learn
- Pandas
- HTML
- CSS

## Dataset
Appliances Energy Prediction Dataset (UCI / Kaggle)

## Model Performance

- R² Score: 0.5581
- MAE: 31.95
- RMSE: 66.50

## How to Run

```bash
pip install -r requirements.txt
python train_model.py
python app.py
```

Then open:

```
http://127.0.0.1:5000
```

## Project Structure

```
dataset/
static/
templates/
app.py
train_model.py
model.pkl
requirements.txt
README.md
```
