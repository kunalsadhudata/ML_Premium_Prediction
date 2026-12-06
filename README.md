
# PremiumPulse | Health Insurance Premium Prediction

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Machine Learning](https://img.shields.io/badge/Machine%20Learning-Regression-orange)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-ML-yellow)
![XGBoost](https://img.shields.io/badge/XGBoost-Regression-red)
![Streamlit](https://img.shields.io/badge/Streamlit-Deployed-FF4B4B)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen)

An end-to-end machine learning project that predicts annual health insurance premiums using customer demographics, medical history, lifestyle factors, genetic risk and insurance plan information.

The application uses an age-based model selection approach to capture different premium prediction patterns across customer segments.

**[Launch Live Streamlit Application](https://mlpremiumprediction-f6gv6y2imsteunwijr8zsp.streamlit.app/)**

---

## Project Overview

| Metric | Details |
|---|---|
| Original dataset | 50,000 records |
| Machine learning task | Supervised regression |
| Customer segments | 2 |
| Application inputs | 12 |
| Model features | 18 |
| Train-test split | 70:30 |
| Young customer model | Linear Regression |
| Other customer model | XGBoost |
| Deployment | Streamlit Community Cloud |

## Business Problem

Health insurance premiums vary according to customer characteristics, medical conditions, lifestyle choices and insurance coverage.

This project explores how machine learning can:

- Estimate annual health insurance premiums.
- Identify differences in prediction performance across age groups.
- Evaluate the contribution of genetic risk features.
- Compare regression algorithms.
- Deliver predictions through an interactive web application.

## Application Preview

![PremiumPulse Application Preview](screenshots/app_prediction.png)

The application automatically selects the appropriate trained model based on the customer's age and generates an estimated annual premium.

## Dataset and Customer Segmentation

The original dataset contains 50,000 customer records.

| Customer segment | Original records | Cleaned records |
|---|---:|---:|
| Young customers (Age ≤ 25) | 20,096 | 20,086 |
| Other customers (Age > 25) | 29,904 | 29,822 |
| **Total** | **50,000** | **49,908** |

**Target variable:** `annual_premium_amount`

The source datasets are retained locally pending confirmation of publication permissions.

## Machine Learning Workflow

```mermaid
flowchart TD
    A[Customer Dataset] --> B[Data Cleaning and EDA]
    B --> C[Age-Based Segmentation]
    C --> D[Young Customers]
    C --> E[Other Customers]
    D --> F[Feature Engineering]
    E --> G[Feature Engineering]
    F --> H[Linear Regression]
    G --> I[XGBoost Regression]
    H --> J[Saved Models and Scalers]
    I --> J
    J --> K[Prediction Pipeline]
    K --> L[Streamlit Application]
```

## Feature Engineering

The prediction pipeline incorporates:

- Numerical feature scaling using MinMaxScaler.
- One-hot encoding of categorical variables.
- Ordinal encoding of insurance plans.
- Medical history risk-score calculation.
- Normalized medical risk scores.
- Genetic risk features.
- Age-based model selection.

## Model Performance

The following R² scores were recorded in the development notebooks.

| Dataset | Linear Regression | Ridge | XGBoost |
|---|---:|---:|---:|
| Full dataset | 0.9281 | 0.9281 | 0.9782 |
| Young customers | 0.6048 | 0.6048 | 0.6032 |
| Young + genetic risk | **0.9887** | 0.9887 | 0.9877 |
| Other customers | 0.9538 | 0.9538 | 0.9948 |
| Other + genetic risk | 0.9538 | 0.9538 | **0.9948** |

The XGBoost test scores shown above represent the initial configurations before hyperparameter tuning.

## Key Analytical Findings

### Genetic Risk and Young Customers

Adding the genetic risk feature substantially improved the recorded performance of the younger customer model.

| Evaluation metric | Before | After |
|---|---:|---:|
| R² | 0.6048 | 0.9887 |
| RMSE | 1,733.69 | 292.80 |

The recorded RMSE decreased by approximately **83.11%**.

This improvement is specific to the development dataset and requires further validation before real-world interpretation.

### Final Model Selection

| Component | Young customers | Other customers |
|---|---|---|
| Age group | ≤ 25 | > 25 |
| Algorithm | Linear Regression | Tuned XGBoost |
| Scaler | MinMaxScaler | MinMaxScaler |
| Model features | 18 | 18 |

The tuned XGBoost model achieved a recorded best cross-validation R² of 0.9971. This is a cross-validation result, not a separately verified final test-set score.

## Application Features

- Professional insurance-inspired UI with custom styling.
- Three organized input sections: Personal, Financial & Insurance, and Health & Lifestyle.
- Responsive desktop and mobile layout.
- Interactive customer input form with contextual tooltips.
- Annual premium and monthly equivalent display.
- Dynamic customer segment and model information.
- Calculate Premium and Reset Form actions.
- Twelve configurable customer attributes.
- Automated feature preprocessing.
- Medical risk-score calculation.
- Age-based model routing.
- Real-time premium estimation.
- Browser-based application deployment.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data manipulation | Pandas, NumPy |
| Machine learning | Scikit-learn, XGBoost |
| Model serialization | Joblib |
| Development | Jupyter Notebook, VS Code |
| Application | Streamlit |
| Version control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## Repository Structure

```text
ML_Premium_Prediction/
├── artifacts/
│   ├── model_young.joblib
│   ├── model_rest.joblib
│   ├── scaler_young.joblib
│   └── scaler_rest.joblib
├── screenshots/
│   └── app_prediction.png
├── main.py
├── prediction_helper.py
├── requirements.txt
├── .gitignore
└── README.md
```

Development notebooks and datasets are retained locally pending publication review.

## Run Locally

Clone the repository:

```bash
git clone https://github.com/kunalsadhudata/ML_Premium_Prediction.git
cd ML_Premium_Prediction
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install dependencies on Windows:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Launch the application:

```powershell
.\.venv\Scripts\python.exe -m streamlit run main.py
```

Open `http://localhost:8501` in your browser.

## Functional Validation

Both age-based prediction paths were successfully tested locally.

| Test case | Model | Predicted premium | Status |
|---|---|---:|---|
| Age 22 | Linear Regression | 4,000 | Passed |
| Age 35 | XGBoost | 7,621 | Passed |

### Additional UI and Boundary Validation

| Test case | Result | Status |
|---|---|---|
| Age 18 | Linear Regression - 4,004 | Passed |
| Age 25 | Linear Regression - 3,997 | Passed |
| Age 26 | XGBoost - 7,621 | Passed |
| Maximum numerical inputs | XGBoost - 10,611 | Passed |
| Reset Form | Inputs and prediction cleared | Passed |
| Mobile viewport | Responsive stacked layout | Visual check passed |

These tests verify application functionality rather than predictive accuracy.

## Limitations

- Pre-split feature scaling may introduce data leakage into reported evaluation metrics.
- The origin and predictive validity of the genetic risk feature require further verification.
- Genetic risk handling for older customers requires additional consistency checks.
- Independent model retraining and external validation have not been completed.
- Model fairness across demographic groups has not been independently assessed.
- Switching models at age 25 may introduce discontinuities in predicted premiums.
- Predictions at extreme input values require additional validation.
- The displayed INR currency assumes the training target is denominated in Indian rupees; this remains unverified.
- Predictions are educational estimates, not official insurance quotations.

## Future Improvements

- Improve prediction continuity across age-based model boundaries.
- Improved input validation and error handling.
- Automated prediction tests.
- Leakage-safe preprocessing pipelines.
- Model explainability and feature importance analysis.
- Independent model evaluation and fairness assessment.

## Project Acknowledgement

Developed as a guided educational machine learning project and extended for portfolio presentation, application deployment and technical documentation.

## Author

**Kunal Sadhu**

[GitHub Profile](https://github.com/kunalsadhudata)

---

*This project demonstrates machine learning development, feature engineering, regression modelling and interactive application deployment for educational purposes.*
