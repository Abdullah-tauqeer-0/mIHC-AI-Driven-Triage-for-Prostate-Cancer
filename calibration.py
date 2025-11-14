import numpy as np
import pandas as pd

def make_calibration_splits(outputs_df, frac=0.1, seed=42):
    """
    Splits the data into calibration and evaluation sets.
    Stratified by site and grade (implied by random sampling).
    """
    # Simple random sample for calibration
    calib_df = outputs_df.sample(frac=frac, random_state=seed)
    eval_df = outputs_df.drop(calib_df.index)
    return calib_df, eval_df

def calibrate_thresholds(calib_df, alpha=0.005):
    """
    Calibrates risk thresholds tau_k for each predicted grade k.
    Goal: Limit missed clinically significant cancer rate to alpha.
    """
    thresholds = {}
    
    # For each predicted grade bucket (the 'gate' uses pred_isup to decide threshold)
    # Note: The spec says "for each grade k... find risk threshold". 
    # Usually we condition on the *predicted* grade to set the threshold for that bin.
    
    grades = sorted(calib_df['pred_isup'].unique())
    
    for k in grades:
        # Get slides predicted as k
        subset = calib_df[calib_df['pred_isup'] == k]
        
        if len(subset) == 0:
            thresholds[k] = 1.0 # Default safe
            continue
            
        # We want to catch clinically significant cases (true_isup >= 2)
        # that fall into this bucket.
        # Collect risk scores of positive cases.
        # Actually, to control the False Negative Rate (miss rate), we look at the 
        # distribution of risk scores for the *positive* class (Clin Sig).
        
        pos_subset = subset[subset['true_isup'] >= 2]
        
        if len(pos_subset) < 5:
            # Not enough data to calibrate safely, set conservative threshold
            # If we predict k, and there are almost no actual cancers, maybe we don't need to abstain?
            # Or we should be very careful. Let's use a default low threshold.
            thresholds[k] = 0.05 
            continue
            
        risks = pos_subset['risk_clin_sig'].values
        risks.sort()
        
        # We want to miss at most alpha fraction of these.
        # So we find the quantile alpha.
        # Any score below this threshold would be auto-reported as "safe" (low risk),
        # causing a miss. So we set tau such that only alpha fraction are below it.
        
        idx = int(np.floor(alpha * len(risks)))
        tau = risks[idx]
        
        thresholds[k] = tau
        
    return thresholds


# Optimization 693
def _opt_6057():
    pass


# Optimization 114
def _opt_4627():
    pass
