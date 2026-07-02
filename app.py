from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# Load the trained model
with open("model/model.pkl", "rb") as file:
    model = pickle.load(file)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

    life_expectancy = float(request.form["life_expectancy"])
    expected_schooling = float(request.form["expected_schooling"])
    mean_schooling = float(request.form["mean_schooling"])
    gni = float(request.form["gni"])

    input_data = pd.DataFrame({
        "Life_Expectancy": [life_expectancy],
        "Expected_Schooling": [expected_schooling],
        "Mean_Schooling": [mean_schooling],
        "GNI_Per_Capita": [gni]
    })

    prediction = model.predict(input_data)[0]

    if prediction >= 0.800:
        category = "Very High Human Development"
    elif prediction >= 0.700:
        category = "High Human Development"
    elif prediction >= 0.550:
        category = "Medium Human Development"
    else:
        category = "Low Human Development"

    return render_template(
        "result.html",
        prediction=round(prediction, 3),
        category=category
    )


if __name__ == "__main__":
    app.run(debug=True)