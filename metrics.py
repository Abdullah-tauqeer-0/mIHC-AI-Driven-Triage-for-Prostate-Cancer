import pandas as pd
import numpy as np

def compute_metrics(df, auto_flags, abstain_flags):
    """
    Computes all requested metrics.
    df: DataFrame containing true_isup, pred_isup, risk_clin_sig
    """
    n_test = len(df)
    
    # 1. Volumes
    auto_n = sum(auto_flags)
    abstain_n = sum(abstain_flags)
    auto_pct = (auto_n / n_test) * 100
    abstain_pct = (abstain_n / n_test) * 100
    
    print(f"Total Slides: {n_test}")
    print(f"Auto Reported: {auto_n} ({auto_pct:.1f}%)")
    print(f"Abstained: {abstain_n} ({abstain_pct:.1f}%)")
    
    # 2. False Negatives
    # Definitions
    # Missed Cancer: True >= 1, but classified as Low Risk (Pred <= 1)
    # Missed Clin Sig: True >= 2, but classified as Low Risk or Benign (Pred <= 1)
    
    # Baseline (No Triage)
    # The model decision is just pred_isup.
    # FN Any: True >= 1 AND Pred <= 1
    fn_any_no_triage = len(df[(df['true_isup'] >= 1) & (df['pred_isup'] <= 1)])
    
