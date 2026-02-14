import streamlit as st
import pandas as pd
import numpy as np
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import matplotlib.pyplot as plt
import seaborn as sns
import pickle
import os

# Set page configuration
st.set_page_config(page_title="Titanic Survival Prediction", layout="wide")
st.title("🚢 Titanic Survival Prediction Model")

# Sidebar for navigation
page = st.sidebar.radio("Select Page", ["Model Training", "Make Predictions", "Model Performance"])

# Load data
@st.cache_data
def load_data():
    data = pd.read_csv('titanic_cleaned.csv')
    # Drop unnecessary columns
    if 'Unnamed: 0' in data.columns:
        data = data.drop(columns=['Unnamed: 0'])
    if 'Embarked' in data.columns:
        data = data.drop(columns=['Embarked'])
    return data

@st.cache_resource
def train_models(data):
    """Train both SVM and Random Forest models"""
    
    x = data.drop(columns=['Survived'])
    y = data['Survived']
    
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
    
    # Scale features for SVM
    scaler = StandardScaler()
    x_train_scaled = scaler.fit_transform(x_train)
    x_test_scaled = scaler.transform(x_test)
    
    # Train Improved SVM
    param_grid_improved = {
        'C': [0.1, 1, 10, 100],
        'gamma': [0.001, 0.01, 0.1, 1],
        'kernel': ['rbf', 'linear', 'poly'],
        'class_weight': ['balanced']
    }
    
    svm_grid = GridSearchCV(
        SVC(class_weight='balanced'),
        param_grid_improved,
        cv=5,
        scoring='accuracy',
        n_jobs=-1
    )
    svm_grid.fit(x_train_scaled, y_train)
    
    # Train Random Forest
    rf_param_grid = {
        'n_estimators': [100, 200],
        'max_depth': [10, 20, None],
        'min_samples_split': [2, 5],
        'class_weight': ['balanced']
    }
    
    rf_grid = GridSearchCV(
        RandomForestClassifier(random_state=42),
        rf_param_grid,
        cv=5,
        scoring='accuracy',
        n_jobs=-1
    )
    rf_grid.fit(x_train, y_train)
    
    return {
        'svm_model': svm_grid.best_estimator_,
        'rf_model': rf_grid.best_estimator_,
        'svm_params': svm_grid.best_params_,
        'rf_params': rf_grid.best_params_,
        'svm_cv_score': svm_grid.best_score_,
        'rf_cv_score': rf_grid.best_score_,
        'scaler': scaler,
        'x_train': x_train,
        'x_test': x_test,
        'y_train': y_train,
        'y_test': y_test,
        'x_train_scaled': x_train_scaled,
        'x_test_scaled': x_test_scaled,
        'feature_names': x.columns.tolist()
    }

# Load data
data = load_data()

# Train models
models = train_models(data)

if page == "Model Training":
    st.header("Model Training Information")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 SVM Model")
        st.write(f"**Best Parameters:**")
        for param, value in models['svm_params'].items():
            st.write(f"- {param}: {value}")
        st.write(f"**Cross-Validation Score:** {models['svm_cv_score']:.4f}")
        svm_test_acc = models['svm_model'].score(models['x_test_scaled'], models['y_test'])
        st.write(f"**Test Accuracy:** {svm_test_acc:.4f}")
    
    with col2:
        st.subheader("🌲 Random Forest Model")
        st.write(f"**Best Parameters:**")
        for param, value in models['rf_params'].items():
            st.write(f"- {param}: {value}")
        st.write(f"**Cross-Validation Score:** {models['rf_cv_score']:.4f}")
        rf_test_acc = models['rf_model'].score(models['x_test'], models['y_test'])
        st.write(f"**Test Accuracy:** {rf_test_acc:.4f}")
    
    st.markdown("---")
    st.subheader("📈 Model Comparison")
    
    svm_acc = models['svm_model'].score(models['x_test_scaled'], models['y_test'])
    rf_acc = models['rf_model'].score(models['x_test'], models['y_test'])
    
    comparison_df = pd.DataFrame({
        'Model': ['SVM', 'Random Forest'],
        'CV Score': [models['svm_cv_score'], models['rf_cv_score']],
        'Test Accuracy': [svm_acc, rf_acc]
    })
    
    st.dataframe(comparison_df, use_container_width=True)
    
    best_model = 'Random Forest' if rf_acc > svm_acc else 'SVM'
    st.success(f"✅ Best Model: **{best_model}**")

elif page == "Make Predictions":
    st.header("Make a Survival Prediction")
    
    st.subheader("Enter Passenger Details:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        pclass = st.selectbox("Passenger Class", [1, 2, 3])
        age = st.number_input("Age", min_value=0, max_value=120, value=30)
        fare = st.number_input("Fare", min_value=0.0, value=50.0)
    
    with col2:
        sex = st.selectbox("Sex", ['male', 'female'])
        sibsp = st.number_input("Number of Siblings/Spouses", min_value=0, max_value=10, value=0)
        parch = st.number_input("Number of Parents/Children", min_value=0, max_value=10, value=0)
    
    if st.button("🔮 Predict", use_container_width=True):
        # Create input dataframe with exact feature names from training
        input_data = pd.DataFrame({
            col: [] for col in models['feature_names']
        })
        
        # Prepare input data based on feature names
        input_dict = {}
        for feature in models['feature_names']:
            if feature == 'Pclass':
                input_dict[feature] = pclass
            elif feature in ['Gender', 'Sex']:
                input_dict[feature] = 1 if sex == 'male' else 0
            elif feature == 'Age':
                input_dict[feature] = age
            elif feature == 'SibSp':
                input_dict[feature] = sibsp
            elif feature == 'Parch':
                input_dict[feature] = parch
            elif feature == 'Fare':
                input_dict[feature] = fare
        
        input_data = pd.DataFrame([input_dict])
        
        # Get predictions from both models
        svm_pred = models['svm_model'].predict(models['scaler'].transform(input_data))[0]
        rf_pred = models['rf_model'].predict(input_data)[0]
        
        # Get prediction probabilities
        svm_proba = models['svm_model'].decision_function(models['scaler'].transform(input_data))[0]
        rf_proba = models['rf_model'].predict_proba(input_data)[0]
        
        st.markdown("---")
        st.subheader("Prediction Results:")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**SVM Model Prediction:**")
            if svm_pred == 1:
                st.success("✅ **SURVIVED**")
            else:
                st.error("❌ **DID NOT SURVIVE**")
        
        with col2:
            st.write("**Random Forest Model Prediction:**")
            if rf_pred == 1:
                st.success("✅ **SURVIVED**")
            else:
                st.error("❌ **DID NOT SURVIVE**")
        
        st.markdown("---")
        
        col1, col2 = st.columns(2)
        with col1:
            st.write("**SVM Confidence:**")
            confidence = abs(svm_proba) / (1 + abs(svm_proba)) * 100
            st.write(f"{confidence:.2f}%")
        
        with col2:
            st.write("**Random Forest Confidence:**")
            confidence_rf = max(rf_proba) * 100
            st.write(f"{confidence_rf:.2f}%")
    else:
        st.info("👆 Click the 'Predict' button to get predictions")

elif page == "Model Performance":
    st.header("Model Performance Metrics")
    
    svm_pred = models['svm_model'].predict(models['x_test_scaled'])
    rf_pred = models['rf_model'].predict(models['x_test'])
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 SVM Classification Report")
        svm_report = classification_report(models['y_test'], svm_pred, output_dict=True)
        st.text(classification_report(models['y_test'], svm_pred))
        
        # Confusion Matrix for SVM
        st.subheader("SVM Confusion Matrix")
        svm_cm = confusion_matrix(models['y_test'], svm_pred)
        
        fig, ax = plt.subplots(figsize=(6, 5))
        sns.heatmap(svm_cm, annot=True, fmt='d', cmap='Blues', ax=ax, 
                   xticklabels=['Did Not Survive', 'Survived'],
                   yticklabels=['Did Not Survive', 'Survived'])
        ax.set_ylabel('True label')
        ax.set_xlabel('Predicted label')
        ax.set_title('SVM Confusion Matrix')
        st.pyplot(fig)
    
    with col2:
        st.subheader("🌲 Random Forest Classification Report")
        rf_report = classification_report(models['y_test'], rf_pred, output_dict=True)
        st.text(classification_report(models['y_test'], rf_pred))
        
        # Confusion Matrix for RF
        st.subheader("Random Forest Confusion Matrix")
        rf_cm = confusion_matrix(models['y_test'], rf_pred)
        
        fig, ax = plt.subplots(figsize=(6, 5))
        sns.heatmap(rf_cm, annot=True, fmt='d', cmap='Greens', ax=ax,
                   xticklabels=['Did Not Survive', 'Survived'],
                   yticklabels=['Did Not Survive', 'Survived'])
        ax.set_ylabel('True label')
        ax.set_xlabel('Predicted label')
        ax.set_title('Random Forest Confusion Matrix')
        st.pyplot(fig)
    
    st.markdown("---")
    st.subheader("📈 Accuracy Comparison")
    
    svm_acc = accuracy_score(models['y_test'], svm_pred)
    rf_acc = accuracy_score(models['y_test'], rf_pred)
    
    fig, ax = plt.subplots(figsize=(8, 5))
    models_list = ['SVM', 'Random Forest']
    accuracies = [svm_acc, rf_acc]
    colors = ['#1f77b4', '#2ca02c']
    
    bars = ax.bar(models_list, accuracies, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
    ax.set_ylabel('Accuracy', fontsize=12)
    ax.set_title('Model Accuracy Comparison', fontsize=14, fontweight='bold')
    ax.set_ylim([0, 1])
    
    for bar, acc in zip(bars, accuracies):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
               f'{acc:.2%}',
               ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    st.pyplot(fig)

st.sidebar.markdown("---")
st.sidebar.info(
    "This app demonstrates the Titanic Survival Prediction Model with both SVM and Random Forest classifiers. "
    "Use the navigation menu to explore model training, make predictions, and view performance metrics."
)
