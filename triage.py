import pandas as pd

def apply_grade_aware_gate(outputs_df, thresholds):
    """
    Applies the abstain gate.
    
    Logic:
    k = pred_isup
    if risk_clin_sig < thresholds[k]:
        Auto Report (Safe)
    else:
        Abstain (Send to IHC/Manual Review)
    """
    auto_flags = []
    abstain_flags = []
    
    for _, row in outputs_df.iterrows():
        k = int(row['pred_isup'])
        risk = row['risk_clin_sig']
        
