from sklearn.metrics import precision_score, recall_score, f1_score
import pandas as pd

df = pd.read_csv('data/transactions.csv')
from scorer import score_transactions
scored = score_transactions(df)

# Predict high-risk if risk_level == 'high'
y_true = df['label_return']
y_pred = (scored['risk_level'] == 'high').astype(int)

precision = precision_score(y_true, y_pred, zero_division=0)
recall = recall_score(y_true, y_pred, zero_division=0)
f1 = f1_score(y_true, y_pred, zero_division=0)

fp_count = ((y_pred == 1) & (y_true == 0)).sum()
total_neg = (y_true == 0).sum()

print(f"Precision: {precision:.2f}")
print(f"Recall: {recall:.2f}")
print(f"F1: {f1:.2f}")
print(f"False positives: {fp_count} out of {total_neg} good transactions")
print(f"False-positive rate: {fp_count / total_neg:.2%}")