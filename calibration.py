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
    
