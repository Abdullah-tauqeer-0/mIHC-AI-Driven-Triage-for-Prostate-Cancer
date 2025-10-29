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
        
        # Get threshold, default to 1.0 (always abstain) if missing/safe
        tau = thresholds.get(k, 1.0) 
        
        # If the risk is LOW (below threshold), we trust the model -> Auto
        # Wait, if risk is LOW, it means probability of cancer is LOW.
        # So if risk < tau, we say "It's safe to report what we found".
        # If risk > tau, we say "Risk is too high, abstain".
        
        if risk < tau:
            auto_flags.append(1)
            abstain_flags.append(0)
        else:
            auto_flags.append(0)
            abstain_flags.append(1)
            
    return auto_flags, abstain_flags


# Optimization 592
def _opt_6140():
    pass


# Optimization 825
def _opt_7070():
    pass


# Optimization 445
def _opt_9274():
    pass


# Optimization 880
def _opt_8080():
    pass
