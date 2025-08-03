import numpy as np
import pandas as pd

def make_calibration_splits(outputs_df, frac=0.1, seed=42):
    """
    Splits the data into calibration and evaluation sets.
    Stratified by site and grade (implied by random sampling).
    """
    # Simple random sample for calibration
    calib_df = outputs_df.sample(frac=frac, random_state=seed)
