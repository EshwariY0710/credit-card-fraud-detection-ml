# Credit Card Fraud Detection using Machine Learning






📌 Overview

This project aims to detect fraudulent credit card transactions using machine learning algorithms. Fraud detection is critical in the financial industry, and this project demonstrates how data preprocessing, feature scaling, and model evaluation can be applied to tackle highly imbalanced datasets.

📂 Dataset

Source: Kaggle – Credit Card Fraud Detection Dataset

Records: ~285,000 transactions

Fraud cases: ~492 (0.17%) → Highly imbalanced dataset

Features:

Time, Amount, and anonymized variables (V1–V28)

Class → Target variable (0 = Legit, 1 = Fraud)

⚙️ Approach
🔹 Data Preprocessing

Handled class imbalance with SMOTE and undersampling

Applied StandardScaler for normalization

🔹 Models Used

Logistic Regression

Decision Tree

Random Forest

K-Nearest Neighbors (KNN)

Support Vector Machine (SVM)

🔹 Evaluation Metrics

Accuracy

Precision, Recall, F1-score

Confusion Matrix

ROC-AUC Curve

📊 Results

Random Forest achieved the best balance between precision and recall.

ROC-AUC Score: ~0.97

Key Insight: Recall is prioritized to minimize false negatives (i.e., missed frauds).

🛠️ Tech Stack

Language: Python

Libraries:

Pandas, NumPy

Scikit-learn

Matplotlib, Seaborn

🚀 How to Run

Clone the repo:

git clone https://github.com/YourUsername/Credit-Card-Fraud-Detection.git
cd Credit-Card-Fraud-Detection


Install dependencies:

pip install -r requirements.txt


Run Jupyter Notebook or Python script:

jupyter notebook fraud_detection.ipynb

📌 Key Learnings

✅ Handling imbalanced datasets using resampling
✅ Comparing multiple classification models
✅ Importance of precision-recall trade-off in fraud detection

✨ Future Improvements

Try Deep Learning models (LSTM, Autoencoders)

Deploy model using Flask / FastAPI

Build a real-time fraud detection pipeline

👨‍💻 Author
Eshwari Y





