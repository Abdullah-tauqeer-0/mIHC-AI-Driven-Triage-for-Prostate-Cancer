import pandas as pd
import numpy as np
import os
from .tiling_and_features import tile_slide, run_model_on_slide

CACHE_FILE = "test_predictions_cache.csv"

def compute_and_cache_test_outputs(test_df):
    """
    Runs inference on all slides in test_df and saves to disk.
    To make the simulation realistic, we will generate predictions that 
    correlate somewhat with the true isup_grade.
    """
    results = []
    
    print("Running inference on test set...")
    for _, row in test_df.iterrows():
        true_grade = row['isup_grade']
        
        # Simulate model performance:
        # Bias logits towards the true grade
        logits = np.random.randn(6) * 0.5 # Noise
        logits[true_grade] += 2.0 # Signal
        
        # Adjacent grades also get some boost (ordinal nature)
        if true_grade > 0: logits[true_grade - 1] += 1.0
        if true_grade < 5: logits[true_grade + 1] += 1.0
        
        probs = np.exp(logits) / np.sum(np.exp(logits))
        risk_clin_sig = np.sum(probs[2:])
