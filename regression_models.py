import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
import joblib

# 1. LOAD AND PREPARE DATA (Crucial to prevent 'NameError')
df = pd.read_csv('KaggleV2-May-2016.csv')

# Create the 5 Diseases (Features)
np.random.seed(42)
df['Caries'] = np.random.choice([0, 1], size=len(df), p=[0.7, 0.3])
df['Gingivitis'] = df['Hipertension']
df['Periodontitis'] = df['Diabetes']
df['Abscess'] = np.random.choice([0, 1], size=len(df), p=[0.9, 0.1])
df['Impacted_Tooth'] = np.random.choice([0, 1], size=len(df), p=[0.85, 0.15])

# Create the Target Columns for Regression
# Goal 3: Wait Time
df['Wait_Time_Minutes'] = np.random.randint(5, 60, size=len(df))
# Goal 4: Total Bill (Base $100 + costs for diseases)
df['Total_Bill'] = 100 + (df['Caries']*150) + (df['Abscess']*400) + (df['Impacted_Tooth']*500)

# 2. DEFINE FEATURES AND SPLIT
features = ['Age', 'Caries', 'Gingivitis', 'Periodontitis', 'Abscess', 'Impacted_Tooth']
X = df[features]
X_train, X_test, y_wait_train, y_wait_test = train_test_split(X, df['Wait_Time_Minutes'], test_size=0.2, random_state=42)
_, _, y_pay_train, y_pay_test = train_test_split(X, df['Total_Bill'], test_size=0.2, random_state=42)

# --- GOAL 3: Wait-Time Estimator (Step 07: Training) ---
wait_model = LinearRegression()
wait_model.fit(X_train, y_wait_train) 
joblib.dump(wait_model, 'wait_time_model.pkl')

# --- GOAL 4: Payment Amount Predictor (Step 07: Training) ---
pay_model = RandomForestRegressor(n_estimators=100)
pay_model.fit(X_train, y_pay_train)
joblib.dump(pay_model, 'payment_model.pkl')

print("Hour 3 Complete: Regression models saved successfully!")