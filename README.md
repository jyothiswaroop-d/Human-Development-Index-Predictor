<<<<<<< HEAD
# Human Development Index (HDI) Predictor

## Project Overview

The **Human Development Index (HDI) Predictor** is a Machine Learning web application developed using **Python**, **Scikit-learn**, and **Flask**. The application predicts the **Human Development Index (HDI)** of a country based on four key development indicators:

* Life Expectancy
* Expected Years of Schooling
* Mean Years of Schooling
* Gross National Income (GNI) per Capita

The application also classifies the predicted HDI into one of the four Human Development categories:

* Very High Human Development
* High Human Development
* Medium Human Development
* Low Human Development

---

# Objective

The objective of this project is to develop a machine learning model that predicts the Human Development Index (HDI) using socio-economic indicators. The project demonstrates the complete machine learning lifecycle, including data preprocessing, exploratory data analysis, model training, evaluation, model deployment, and web application development.

---

# Dataset

The project uses the official **United Nations Development Programme (UNDP)** Human Development Report dataset.

### Features Used

* Life Expectancy
* Expected Years of Schooling
* Mean Years of Schooling
* GNI Per Capita

### Target Variable

* Human Development Index (HDI)

---

# Technologies Used

* Python
* NumPy
* Pandas
* Matplotlib
* Seaborn
* Scikit-learn
* Flask
* Pickle
* HTML
* CSS
* Git
* GitHub

---

# Project Structure

```text
HDI-Predictor/
│
├── dataset/
│   ├── HDR25_Statistical_Annex_HDI_Table.xlsx
│   └── hdi_cleaned.csv
│
├── notebooks/
│   └── HDI_Predictor.ipynb
│
├── model/
│   └── model.pkl
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── static/
│   ├── style.css
│
├── screenshots/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Machine Learning Workflow

1. Dataset Collection
2. Data Cleaning
3. Exploratory Data Analysis (EDA)
4. Feature Selection
5. Train-Test Split
6. Linear Regression Model Training
7. Model Evaluation
8. Save Trained Model
9. Flask Web Application
10. Prediction of HDI and Human Development Category

---

# Model Used

**Linear Regression**

The model was trained using the following input features:

* Life Expectancy
* Expected Years of Schooling
* Mean Years of Schooling
* GNI Per Capita

The trained model is saved as **model.pkl** using the Pickle library.

---

# Model Evaluation

The model was evaluated using the following metrics:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

### Model Performance

* MAE: **0.0169**
* MSE: **0.000509**
* RMSE: **0.0226**
* R² Score: **0.9723**

The model achieved an **R² score of 97.23%**, indicating excellent prediction performance.

---

# Application Features

* Predicts Human Development Index (HDI)
* Classifies Human Development Level
* Simple and user-friendly interface
* Real-time prediction using Flask
* Responsive web interface

---

# Human Development Categories

| HDI Range       | Category                    |
| --------------- | --------------------------- |
| 0.800 and above | Very High Human Development |
| 0.700 – 0.799   | High Human Development      |
| 0.550 – 0.699   | Medium Human Development    |
| Below 0.550     | Low Human Development       |

---

# Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd HDI-Predictor
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

# Screenshots

Add screenshots of:

* Home Page
* Prediction Result
* Correlation Heatmap
* Pair Plot
* Actual vs Predicted Graph

Store them in the **screenshots/** folder.

---

# Future Scope

* Improve prediction accuracy using advanced machine learning algorithms.
* Compare multiple regression models.
* Deploy the application to a cloud platform.
* Add interactive data visualizations.
* Integrate real-time datasets for future updates.

---

# Conclusion

The Human Development Index Predictor successfully demonstrates the complete machine learning workflow, from data preprocessing and visualization to model development and deployment using Flask. The project provides an intuitive web interface for predicting HDI based on key socio-economic indicators and serves as a practical example of applying machine learning to real-world development analysis.


=======
# Human-Development-Index-Predictor
A Machine Learning and Flask-based web application for predicting the Human Development Index (HDI) using socio-economic indicators.
>>>>>>> 96b432e3ddacaead7ec7acc685bf39480c42aa34
