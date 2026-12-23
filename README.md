# house-price-prediction-ml
A Machine Learning project that predicts house prices using a Random Forest Regressor, built with Python, Scikit-learn, and Streamlit.
# House Price Prediction using Machine Learning

## Project Overview

This project uses Machine Learning to predict house sale prices based on important property features.

A **Random Forest Regressor** is trained using the Ames Housing dataset. A Streamlit web application allows users to enter house details and receive an estimated selling price.

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Joblib
- Streamlit
- Google Colab

## Dataset

The project uses the Ames Housing dataset, containing information about residential properties and their sale prices.

- Total records: 1,460
- Original features: 80 predictors
- Target variable: `SalePrice`

## Machine Learning Workflow

1. Dataset loading and exploration
2. Data preprocessing
3. Feature selection
4. Train-test splitting
5. Model training using Random Forest Regressor
6. Model evaluation
7. Model serialization using Joblib
8. Deployment using Streamlit

## Features Used

The model uses eight numerical features:

- Overall Quality
- Above-ground Living Area
- Garage Capacity
- Total Basement Area
- Year Built
- Full Bathrooms
- Number of Bedrooms
- Lot Area

## Project Structure

```text
house-price-prediction-ml/
│
├── app.py
├── house_price_model.pkl
├── preprocessor.pkl
├── selected_features.pkl
├── requirements.txt
└── README.md
```

## Run Locally

Clone the repository:

```bash
git clone https://github.com/vbhavana8899-dev/house-price-prediction.git
```

Navigate to the project directory:

```bash
cd house-price-prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

## Model

The project uses a Random Forest Regressor with 100 estimators and a random state of 42.

Missing numerical values are handled using median imputation.

## Future Improvements

- Experiment with additional machine learning algorithms.
- Improve feature selection and model performance.
- Add more input features to the web application.
- Improve the user interface.
- Deploy the application for public access.

## URL
https://house-price-prediction-ml-4jenex74izitatazjzshyx.streamlit.app/

## Author

**Bhavana**

AI & Machine Learning Student

