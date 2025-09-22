from data_loading import load_panda_metadata, get_test_split
from inference_cache import compute_and_cache_test_outputs, load_test_outputs
from calibration import make_calibration_splits, calibrate_thresholds
from triage import apply_grade_aware_gate
from metrics import compute_metrics
import os

def main():
    print("Starting MIHC Project Pipeline...")
    
    # 1. Load Data
    print("Loading Metadata...")
    full_df = load_panda_metadata()
    test_df = get_test_split(full_df)
    
    # 2. Inference
    # Check if cached
    try:
        results_df = load_test_outputs()
        print("Loaded cached predictions.")
    except:
        results_df = compute_and_cache_test_outputs(test_df)
        
    # 3. Calibration
    print("Calibrating thresholds...")
    calib_df, eval_df = make_calibration_splits(results_df, frac=0.2)
    thresholds = calibrate_thresholds(calib_df, alpha=0.005)
    print("Thresholds per grade:", thresholds)
    
    # 4. Triage (Apply to full test set for final reporting, or just eval? Spec says "2100 test set")
