import pandas as pd

def apply_grade_aware_gate(outputs_df, thresholds):
    """
    Applies the abstain gate.
    
    Logic:
    k = pred_isup
    if risk_clin_sig < thresholds[k]:
        Auto Report (Safe)
