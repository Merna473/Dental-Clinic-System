import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_absolute_error, classification_report
import joblib

# 1. تحميل البيانات
try:
    df = pd.read_csv('dental_clinic_2025.csv')
except FileNotFoundError:
    print("Error: 'dental_clinic_2025.csv' not found. Please check the file path.")
    exit()

# 2. تجهيز الأعمدة (Feature Engineering)
features = ['Age', 'Reminder_Sent', 'Caries', 'Gingivitis', 'Periodontitis', 'Abscess', 'Impacted_Tooth']

if 'Reminder_Sent' not in df.columns:
    df['Reminder_Sent'] = df['SMS_received']

# تحويل الـ No-show لأرقام للتقييم
if df['No-show'].dtype == 'O':
    df['No-show_numeric'] = df['No-show'].map({'Yes': 1, 'No': 0})
else:
    df['No-show_numeric'] = df['No-show']

X = df[features]

# 3. تقسيم البيانات للتقييم (80% تدريب - 20% اختبار)
X_train, X_test, y_train, y_test = train_test_split(X, df, test_size=0.2, random_state=42)

print("--- Starting Model Training & Evaluation ---")

# --- المهمة 1: توقع الحضور (Classification) ---
noshow_model = RandomForestClassifier(n_estimators=100, random_state=42)
noshow_model.fit(X_train, y_train['No-show'])
# تقييم الموديل
ns_preds = noshow_model.predict(X_test)
print(f"1. No-Show Model Accuracy: {accuracy_score(y_test['No-show'], ns_preds)*100:.2f}%")
joblib.dump(noshow_model, 'noshow_model.pkl')

# --- المهمة 2: توقع نوع العلاج (Classification) ---
treatment_model = RandomForestClassifier(n_estimators=100, random_state=42)
treatment_model.fit(X_train, y_train['Treatment_Method'])
# تقييم الموديل
tr_preds = treatment_model.predict(X_test)
print(f"2. Treatment Model Accuracy: {accuracy_score(y_test['Treatment_Method'], tr_preds)*100:.2f}%")
joblib.dump(treatment_model, 'treatment_model.pkl')

# --- المهمة 3: توقع وقت الانتظار (Regression) ---
wait_model = LinearRegression()
wait_model.fit(X_train, y_train['Wait_Time_Minutes'])
# تقييم الموديل (MAE)
wait_preds = wait_model.predict(X_test)
print(f"3. Wait Time Error (MAE): {mean_absolute_error(y_test['Wait_Time_Minutes'], wait_preds):.2f} minutes")
joblib.dump(wait_model, 'wait_time_model.pkl')

# --- المهمة 4: توقع الفاتورة (Regression) ---
pay_model = RandomForestRegressor(n_estimators=100, random_state=42)
pay_model.fit(X_train, y_train['Total_Bill'])
# تقييم الموديل (MAE)
pay_preds = pay_model.predict(X_test)
print(f"4. Payment Error (MAE): ${mean_absolute_error(y_test['Total_Bill'], pay_preds):.2f}")
joblib.dump(pay_model, 'payment_model.pkl')

print("--- All 4 models trained, evaluated, and saved successfully! ---")