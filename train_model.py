# train_model.py

import joblib
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score  # ✅ Added

# 🔸 Step 1: Create dummy data
np.random.seed(42)
data = {
    'amount': np.random.uniform(10, 2000, 500),
    'time': np.random.randint(0, 24, 500),
    'category': np.random.choice([
        'Travel', 'Grocery-Online', 'Gas-Transport', 'Food & Dining',
        'Entertainment', 'Shopping-Online'], 500)
}
df = pd.DataFrame(data)

# 🔸 Step 2: Encode category as numbers
df['category_encoded'] = df['category'].astype('category').cat.codes

# 🔸 Step 3: Define a simple fraud rule (dummy logic)
df['is_fraud'] = (df['amount'] > 1000).astype(int)

# 🔸 Step 4: Train/Test Split
X = df[['amount', 'time', 'category_encoded']]
y = df['is_fraud']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 🔸 Step 5: Train model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# ✅ Step 6: Predict and evaluate
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred)
recall = recall_score(y_test, y_pred)
f1 = f1_score(y_test, y_pred)

# ✅ Step 7: Print metrics
print("✅ Model Evaluation Metrics:")
print("Accuracy :", round(accuracy, 4))
print("Precision:", round(precision, 4))
print("Recall   :", round(recall, 4))
print("F1 Score :", round(f1, 4))

# 🔸 Step 8: Save the model
joblib.dump(model, 'fraud_model.pkl')
print("✅ Model trained and saved as fraud_model.pkl")
