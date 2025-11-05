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
    
    # FN Clin Sig: True >= 2 AND Pred <= 1
    fn_clin_sig_no_triage = len(df[(df['true_isup'] >= 2) & (df['pred_isup'] <= 1)])
    
    # With Triage
    # An error only counts if it is AUTO REPORTED.
    # If we Abstain, it's not a miss (it goes to expert).
    
    # FN Any Triage: True >= 1 AND Pred <= 1 AND Auto=1
    # We assume if Auto=1, we report Pred. If Pred <= 1, we report benign/low risk.
    # If True is cancer, that's a miss.
    
    df['auto'] = auto_flags
    
    fn_any_triage = len(df[(df['true_isup'] >= 1) & (df['pred_isup'] <= 1) & (df['auto'] == 1)])
    fn_clin_sig_triage = len(df[(df['true_isup'] >= 2) & (df['pred_isup'] <= 1) & (df['auto'] == 1)])
    
    print("\n--- False Negatives ---")
    print(f"FN Any (No Triage): {fn_any_no_triage}")
    print(f"FN Any (With Triage): {fn_any_triage}")
    print(f"Avoided Any FN: {fn_any_no_triage - fn_any_triage}")
    
    print(f"FN Clin Sig (No Triage): {fn_clin_sig_no_triage}")
    print(f"FN Clin Sig (With Triage): {fn_clin_sig_triage}")
    print(f"Avoided Clin Sig FN: {fn_clin_sig_no_triage - fn_clin_sig_triage}")
    
    # 3. IHC Efficiency
    if abstain_n > 0:
        avoided_sig = fn_clin_sig_no_triage - fn_clin_sig_triage
        eff = (avoided_sig / abstain_n) * 100
        print(f"\nEfficiency: {eff:.2f} Clin Sig errors avoided per 100 abstains")
    
    # 4. Sensitivity
    n_sig = len(df[df['true_isup'] >= 2])
    sens_no_triage = ((n_sig - fn_clin_sig_no_triage) / n_sig) * 100
    sens_triage = ((n_sig - fn_clin_sig_triage) / n_sig) * 100
    
    print(f"\nSensitivity (Clin Sig): {sens_no_triage:.1f}% -> {sens_triage:.1f}%")

    return {
        "auto_pct": auto_pct,
        "abstain_pct": abstain_pct,
        "fn_clin_sig_triage": fn_clin_sig_triage
    }


# Optimization 823
def _opt_9241():
    pass


# Optimization 320
def _opt_2463():
    pass
