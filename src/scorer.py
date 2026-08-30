import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression

def score_transactions(df, use_ml=True):
    df = df.copy()
    
    # Rule-based score
    df['risk_score'] = 0
    df.loc[df['payment_method'] == 'COD', 'risk_score'] += 3
    df.loc[df['is_first_purchase'] == True, 'risk_score'] += 3
    df.loc[df['amount'] > 3000, 'risk_score'] += 2
    df.loc[df['email_age_days'] < 3, 'risk_score'] += 1
    df.loc[df['time_of_day'].isin([23, 0, 1, 2]), 'risk_score'] += 2
    df.loc[df['device_trust_score'] < 4, 'risk_score'] += 2
    df.loc[df['cod_frequency'] > 0.7, 'risk_score'] += 1
    
    # ML model (if enabled)
    if use_ml and 'label_return' in df.columns:
        # Features for ML
        feature_cols = ['amount', 'email_age_days', 'device_trust_score', 'cod_frequency', 'avg_order_value']
        X = df[feature_cols].values
        y = df['label_return'].values
        
        # Train simple logistic regression
        model = LogisticRegression(random_state=42, max_iter=1000)
        model.fit(X, y)
        
        # Get ML probability
        df['ml_prob'] = model.predict_proba(X)[:, 1]
        
        # Combine rule score + ML prob
        df['combined_score'] = df['risk_score'] * 0.5 + df['ml_prob'] * 10
        
        # Risk level based on combined score (higher threshold for high risk)
        df['risk_level'] = df['combined_score'].apply(
            lambda x: 'high' if x >= 6.5 else ('medium' if x >= 3 else 'low')
        )
    else:
        # Fallback to rule-based only
        df['risk_level'] = df['risk_score'].apply(
            lambda x: 'high' if x >= 6 else ('medium' if x >= 3 else 'low')
        )
    
    return df

if __name__ == "__main__":
    df = pd.read_csv('data/transactions.csv')
    scored = score_transactions(df, use_ml=True)
    print(scored[['txn_id', 'amount', 'risk_score', 'combined_score', 'risk_level']].head(10))