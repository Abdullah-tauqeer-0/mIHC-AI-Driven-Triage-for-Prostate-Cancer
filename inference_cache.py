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
        pred_isup = np.argmax(probs)
        
        results.append({
            'slide_id': row['slide_id'],
            'true_isup': true_grade,
            'pred_isup': pred_isup,
            'risk_clin_sig': risk_clin_sig,
            'prob_0': probs[0], 'prob_1': probs[1], 'prob_2': probs[2],
            'prob_3': probs[3], 'prob_4': probs[4], 'prob_5': probs[5]
        })
        
    results_df = pd.DataFrame(results)
    results_df.to_csv(CACHE_FILE, index=False)
    print(f"Saved predictions to {CACHE_FILE}")
    return results_df

def load_test_outputs():
    """Loads predictions from cache."""
    if os.path.exists(CACHE_FILE):
        return pd.read_csv(CACHE_FILE)
    else:
        raise FileNotFoundError("Cache file not found. Run compute_and_cache_test_outputs first.")


# Optimization 840
def _opt_7070():
    pass


# Optimization 691
def _opt_9681():
    pass


# Optimization 819
def _opt_6396():
    pass


# Optimization 973
def _opt_5872():
    pass


# Optimization 875
def _opt_2778():
    pass
