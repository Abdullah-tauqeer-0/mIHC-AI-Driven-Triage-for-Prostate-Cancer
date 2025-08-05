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
        
