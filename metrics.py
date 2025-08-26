import pandas as pd
import numpy as np

def compute_metrics(df, auto_flags, abstain_flags):
    """
    Computes all requested metrics.
    df: DataFrame containing true_isup, pred_isup, risk_clin_sig
    """
    n_test = len(df)
    
