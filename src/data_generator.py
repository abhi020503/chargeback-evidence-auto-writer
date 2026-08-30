import pandas as pd
import numpy as np

def generate_transactions(n=300, seed=42):
    np.random.seed(seed)
    
    # Base features
    data = {
        'txn_id': [f"TXN{i:04d}" for i in range(1, n+1)],
        'amount': np.random.randint(500, 5000, n),
        'payment_method': np.random.choice(['UPI', 'Card', 'COD'], n, p=[0.5, 0.3, 0.2]),
        'device_type': np.random.choice(['mobile', 'desktop'], n, p=[0.7, 0.3]),
        'email_age_days': np.random.randint(1, 365, n),
        'is_first_purchase': np.random.choice([True, False], n, p=[0.4, 0.6]),
        'time_of_day': np.random.randint(0, 24, n),
        # New features
        'cod_frequency': np.random.random(n),  # 0-1, how often user uses COD
        'avg_order_value': np.random.randint(1000, 4000, n),
        'device_trust_score': np.random.randint(1, 10, n),  # 1-10, higher = more trusted
    }
    df = pd.DataFrame(data)
    
    # Label high-risk (more realistic patterns)
    df['label_return'] = 0
    
    # Pattern 1: COD + first purchase + high amount + late night
    pattern1 = (
        (df['payment_method'] == 'COD') &
        (df['is_first_purchase'] == True) &
        (df['amount'] > 2500) &
        (df['time_of_day'].isin([23, 0, 1, 2]))
    )
    df.loc[pattern1, 'label_return'] = 1
    
    # Pattern 2: New email + low device trust + high COD frequency
    pattern2 = (
        (df['email_age_days'] < 5) &
        (df['device_trust_score'] < 4) &
        (df['cod_frequency'] > 0.7)
    )
    df.loc[pattern2, 'label_return'] = 1
    
    # Pattern 3: High amount + low avg order value (unusual spike)
    pattern3 = (
        (df['amount'] > df['avg_order_value'] * 1.5) &
        (df['amount'] > 3000)
    )
    df.loc[pattern3, 'label_return'] = 1
    
    # Add noise (5% random returns)
    noise_mask = np.random.random(n) < 0.05
    df.loc[noise_mask, 'label_return'] = 1
    
    return df

if __name__ == "__main__":
    df = generate_transactions(300)
    df.to_csv('data/transactions.csv', index=False)
    print(f"Generated {len(df)} transactions → data/transactions.csv")
    print(f"Return rate: {df['label_return'].mean():.1%}")