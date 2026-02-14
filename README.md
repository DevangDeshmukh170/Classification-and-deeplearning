# Titanic Survival Prediction - Streamlit Deployment

A machine learning web app that predicts Titanic passenger survival using SVM and Random Forest models.

## Features

✨ **Three Main Pages:**
1. **Model Training** - View trained model parameters, cross-validation scores, and model comparison
2. **Make Predictions** - Enter passenger details to get survival predictions from both models
3. **Model Performance** - Classification reports, confusion matrices, and accuracy comparisons

## Setup Instructions

### Step 1: Install Python Dependencies

Open PowerShell in the workspace directory and run:

```powershell
pip install -r requirements.txt
```

### Step 2: Run the Streamlit App

```powershell
streamlit run streamlit_app.py
```

The app will automatically open in your default browser at `http://localhost:8501`

## How to Use

### Model Training Page
- View the best hyperparameters for both SVM and Random Forest models
- Compare cross-validation and test accuracy scores
- See which model performs better

### Make Predictions Page
- Enter passenger details:
  - **Passenger Class** (1, 2, or 3)
  - **Age** (0-120)
  - **Sex** (Male/Female)
  - **Number of Siblings/Spouses**
  - **Number of Parents/Children**
  - **Fare** (ticket price)
- Click "Predict" to get survival predictions from both models
- View confidence levels from each model

### Model Performance Page
- View detailed classification reports for both models
- See confusion matrices for each model
- Compare accuracy scores visually

## Data Requirements

Ensure you have `titanic_cleaned.csv` in the same directory as `streamlit_app.py`.

## Stopping the App

Press `Ctrl+C` in the terminal where Streamlit is running.

## Project Structure

```
d:\Applied AI\
├── streamlit_app.py           # Main Streamlit application
├── requirements.txt            # Python dependencies
├── titanic_cleaned.csv         # Training data
└── README.md                   # This file
```

## Models Used

- **SVM (Support Vector Machine)** 
  - Uses RBF, Linear, and Polynomial kernels
  - Feature scaling applied
  - Balanced class weights

- **Random Forest**
  - 100-200 estimators
  - Max depth optimization
  - Balanced class weights

## Notes

- Models are retrained when the app starts (caching is used for performance)
- All data splits use a fixed random seed for reproducibility
- StandardScaler is used for SVM feature normalization

## Troubleshooting

**Issue: "ModuleNotFoundError"**
- Solution: Ensure all packages in requirements.txt are installed

**Issue: "FileNotFoundError: titanic_cleaned.csv"**
- Solution: Make sure titanic_cleaned.csv is in the same directory

**Issue: App runs slowly on first load**
- Solution: Models are being trained. Subsequent loads will be faster due to caching.
