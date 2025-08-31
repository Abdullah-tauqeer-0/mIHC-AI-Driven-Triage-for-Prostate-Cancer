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
    
