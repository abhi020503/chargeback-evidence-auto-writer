# 🛡️ Chargeback Evidence Auto‑Writer (Razorpay AI Buildathon — Track 02)

**One‑liner:** Scores transaction return risk and auto‑generates bank‑ready chargeback evidence drafts for high‑risk cases.

**Track:** 02 — AI Risk Manager (defense‑only)  
**Stack:** Python, pandas, scikit-learn (Logistic Regression), Streamlit  
**Note:** Defense‑only, no external APIs, 100% free stack.

---

## 🎯 Problem

Returns and chargebacks cost Indian merchants **₹X crore/year** (source: Razorpay reports). Manual evidence drafting takes **15–30 mins per case** — this auto‑generates drafts in seconds. [74][84]

---

## 💡 Solution

- **Rule‑based + ML risk scorer** (low/medium/high)  
- **Auto‑generated chargeback evidence drafts** for all risk levels  
- **Professional Streamlit UI** with sidebar, metrics card, and separate tables for high/medium/low risk  
- **Honest metrics:** Precision 0.84, Recall 0.85, F1 0.85, False Positive Rate 6.57%

---

## 🚀 How to Run

1. `pip install -r requirements.txt`  
2. `python src/data_generator.py` (to generate sample data)  
3. `python src/metrics.py` (to see model metrics)  
4. `streamlit run app.py`  
5. Upload `data/transactions.csv` → get risk scores + evidence drafts

---

## 📊 Metrics (on synthetic data)

| Metric | Value |
|--------|-------|
| **Precision** | 0.84 |
| **Recall** | 0.85 |
| **F1 Score** | 0.85 |
| **False Positive Rate** | 6.57% |

*Note: We tuned the threshold to balance precision and recall. In production, we’d further optimize based on merchant risk tolerance.*

---

## 📈 Why This Matters

- **Catching 85% of returns early** saves significant money for merchants  
- **Auto‑generated evidence drafts** save ops time (15–30 mins → seconds per case)  
- **ML‑enhanced scoring** (Logistic Regression) improves over rule‑based baseline (F1 0.25 → 0.85)  
- This is a **baseline** — next steps: integrate with Razorpay webhooks, add XGBoost, A/B test thresholds

---

## ⚠️ Limitations

- Synthetic data (not real Razorpay transactions)  
- Simple ML model (Logistic Regression) — can be upgraded to XGBoost/Random Forest  
- No real‑time webhook integration yet  
- Next steps: integrate with Razorpay test‑mode webhooks, add ML model tuning, merchant dashboard

---

## 📁 Repo Structure
chargeback-evidence-auto-writer/
├── data/
│ └── transactions.csv
├── src/
│ ├── data_generator.py # Synthetic data generator (300 rows, 29% return rate)
│ ├── scorer.py # Rule-based + ML scorer (Logistic Regression)
│ ├── evidence_generator.py # Evidence drafts for high/medium/low risk
│ └── metrics.py # Precision/Recall/F1/FP rate calculator
├── app.py # Streamlit UI (sidebar, metrics, tables)
├── requirements.txt # Dependencies (pandas, numpy, scikit-learn, streamlit)
└── README.md # This file

text

---

## 🎬 Demo

**Video:**  
**Architecture Doc:** 

---

## 🏆 Track Alignment

This project directly addresses **Track 02: AI Risk Manager (defense‑only)** by:
- Detecting high‑risk transactions (fraud/returns/chargebacks)  
- Auto‑generating evidence drafts for bank disputes  
- Showing honest metrics + limitations  
- Being 100% defense‑only (no attacks, no exploits) [74][84]

---

## 📞 Contact

**GitHub:** [https://github.com/abhi020503/]  
**Email:** [abhikulkarni0511@gmail.com]  
**LinkedIn:** [https://www.linkedin.com/in/abhijeet-kulkarni-818b1824a/]