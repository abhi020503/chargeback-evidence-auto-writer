def generate_evidence(row):
    reasons = []
    if row['payment_method'] == 'COD':
        reasons.append("COD payment")
    if row['is_first_purchase']:
        reasons.append("first purchase")
    if row['amount'] > 3000:
        reasons.append(f"high amount (₹{row['amount']})")
    if row['email_age_days'] < 3:
        reasons.append(f"new email ({row['email_age_days']} days)")
    if row['time_of_day'] in [23, 0, 1, 2]:
        reasons.append(f"late-night order ({row['time_of_day']}:00)")
    
    # Different evidence detail based on risk level
    if row['risk_level'] == 'high':
        evidence = (
            f"🔴 HIGH RISK\n"
            f"Customer: {'first purchase' if row['is_first_purchase'] else 'repeat customer'}, "
            f"email age {row['email_age_days']} days\n"
            f"Order: ₹{row['amount']}, {row['payment_method']}, placed at {row['time_of_day']}:00\n"
            f"Risk reasons: {', '.join(reasons) if reasons else 'none'}\n"
            f"✅ Suggested evidence: delivery OTP, ID proof, call recording consent\n"
            f"⚠️ Action: Flag for manual review before fulfillment"
        )
    elif row['risk_level'] == 'medium':
        evidence = (
            f"🟡 MEDIUM RISK\n"
            f"Order: ₹{row['amount']}, {row['payment_method']}\n"
            f"Risk reasons: {', '.join(reasons) if reasons else 'none'}\n"
            f"💡 Action: Monitor closely, consider sending order confirmation SMS/email"
        )
    else:
        evidence = (
            f"🟢 LOW RISK\n"
            f"Order: ₹{row['amount']}, {row['payment_method']}\n"
            f"✅ Action: Standard processing, no extra verification needed"
        )
    
    return evidence

if __name__ == "__main__":
    import pandas as pd
    df = pd.read_csv('data/transactions.csv')
    from scorer import score_transactions
    scored = score_transactions(df)
    
    # Show one example of each risk level
    for level in ['high', 'medium', 'low']:
        sample = scored[scored['risk_level'] == level].head(1)
        if not sample.empty:
            _, row = sample.iterrows().__next__()
            print(f"=== {level.upper()} ===")
            print(generate_evidence(row))
            print()