from data_loading import load_panda_metadata, get_test_split
from inference_cache import compute_and_cache_test_outputs, load_test_outputs
from calibration import make_calibration_splits, calibrate_thresholds
from triage import apply_grade_aware_gate
from metrics import compute_metrics
import os

def main():
    print("Starting MIHC Project Pipeline...")
    
