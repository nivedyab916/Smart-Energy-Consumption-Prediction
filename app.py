from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("model.pkl", "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():

    values = [
        float(request.form["T_out"]),
        float(request.form["RH_out"]),
        float(request.form["Windspeed"]),
        float(request.form["Pressure"]),
        float(request.form["T1"]),
        float(request.form["RH_1"]),
        float(request.form["Visibility"]),
        float(request.form["Tdewpoint"])
    ]

    prediction = model.predict([values])[0]
    prediction = round(prediction,2)

    if prediction < 50:
        advice = "✅ Low Energy Consumption"

    elif prediction < 150:
        advice = "⚠ Moderate Consumption"

    else:
        advice = "🔴 High Consumption"

    return render_template(
        "index.html",
        prediction=prediction,
       advice=advice
    )

if __name__=="__main__":
    app.run(debug=True)