import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load your 2025 dental data
df = pd.read_csv('dental_clinic_2025.csv')

# --- GOAL 1: No-Show Predictor (Binary) ---
# Features: Age, Reminder_Sent, and Disease flags
features = ['Age', 'Reminder_Sent', 'Caries', 'Gingivitis', 'Periodontitis', 'Abscess', 'Impacted_Tooth']
X = df[features]
y_noshow = df['No-show'].map({'Yes': 1, 'No': 0}) # Convert to numbers

X_train, X_test, y_train, y_test = train_test_split(X, y_noshow, test_size=0.2, random_state=42)

noshow_model = RandomForestClassifier(n_estimators=100)
noshow_model.fit(X_train, y_train)
joblib.dump(noshow_model, 'noshow_model.pkl') # Save the brain

# --- GOAL 2: Treatment Suggester (Multi-class) ---
y_treatment = df['Treatment_Method']
X_train2, X_test2, y_train2, y_test2 = train_test_split(X, y_treatment, test_size=0.2, random_state=42)

treatment_model = RandomForestClassifier(n_estimators=100)
treatment_model.fit(X_train2, y_train2)
joblib.dump(treatment_model, 'treatment_model.pkl') # Save the brain

print("Hour 2 Complete: Classification models saved as .pkl files!")